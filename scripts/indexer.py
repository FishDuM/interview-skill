"""项目文件索引生成器 —— 扫描 projects/ 目录，生成结构化索引 JSON。"""
import re
from pathlib import Path
from shared import PROJECTS_DIR, write_json

# 文件扩展名 → 语言映射
EXT_LANG = {
    ".java": "java",
    ".html": "html",
    ".css": "css",
    ".js": "javascript",
    ".ts": "typescript",
    ".vue": "vue",
    ".jsx": "react",
    ".tsx": "react",
    ".json": "json",
    ".xml": "xml",
    ".yml": "yaml",
    ".yaml": "yaml",
    ".properties": "properties",
}


def _strip_comments_and_strings(text: str) -> str:
    """移除 Java 中的注释和字符串字面量，防止正则误匹配。"""
    # 移除 /* ... */ 注释
    text = re.sub(r'/\*[\s\S]*?\*/', '', text)
    # 移除 // 注释
    text = re.sub(r'//[^\n]*', '', text)
    # 用占位符替换字符串字面量（不改变行号）
    text = re.sub(r'"[^"\\]*(?:\\.[^"\\]*)*"', '""', text)
    return text

# 框架检测关键词
FRAMEWORK_SIGNATURES = {
    "spring-boot": ["application.properties", "application.yml"],
    "spring": ["pom.xml", "build.gradle"],
    "mybatis": ["mybatis-config.xml"],
    "vue": ["vue.config.js", "vite.config.js", "vite.config.ts"],
    "react": [".jsx", ".tsx"],
    "next.js": ["next.config.js", "next.config.mjs", "next.config.ts"],
    "express": ["app.js", "server.js"],
    "django": ["settings.py", "urls.py"],
    "flask": ["app.py"],
}


def detect_language(file_path: Path) -> str | None:
    return EXT_LANG.get(file_path.suffix.lower())


def parse_java_file(file_path: Path) -> dict:
    """解析 Java 源文件，提取类名、方法名。"""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception:
        return {"file": str(file_path.relative_to(PROJECTS_DIR.parent)), "classes": []}

    classes = []
    # 排除注释/字符串中的误匹配后再匹配 class/interface/enum 声明
    code_only = _strip_comments_and_strings(content)
    class_positions = []
    for m in re.finditer(
        r'(?:public\s+)?(?:abstract\s+)?(?:static\s+)?(class|interface|enum)\s+(\w+)',
        code_only
    ):
        class_positions.append((m.start(), m.group(1), m.group(2)))

    # 提取每个类的方法（限定在类体范围内）
    for idx, (pos, class_type, class_name) in enumerate(class_positions):
        end_pos = class_positions[idx + 1][0] if idx + 1 < len(class_positions) else len(content)
        class_body = content[pos:end_pos]
        methods = re.findall(r'(?:(?:public|private|protected)\s+)?(?:\w+\s+)*(\w+)\s*\(', class_body)
        classes.append({
            "name": class_name,
            "type": class_type,
            "methods": list(set(methods))[:30],
        })

    return {
        "file": str(file_path.relative_to(PROJECTS_DIR.parent)),
        "language": "java",
        "classes": classes,
    }


def parse_ts_js_file(file_path: Path) -> dict:
    """解析 TS/JS 文件，提取导出函数和组件。"""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception:
        return {"file": str(file_path.relative_to(PROJECTS_DIR.parent)), "exports": []}

    exports = []
    # 导出函数
    for m in re.finditer(
        r'export\s+(?:async\s+)?function\s+(\w+)', content
    ):
        exports.append({"name": m.group(1), "type": "function"})

    # 导出 const/let/var
    for m in re.finditer(
        r'export\s+(?:const|let|var)\s+(\w+)', content
    ):
        exports.append({"name": m.group(1), "type": "variable"})

    # export default
    if re.search(r'export\s+default', content):
        exports.append({"name": "default", "type": "default_export"})

    return {
        "file": str(file_path.relative_to(PROJECTS_DIR.parent)),
        "language": detect_language(file_path),
        "exports": exports,
    }


def parse_vue_file(file_path: Path) -> dict:
    """解析 Vue SFC，提取组件名、props、methods。"""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception:
        return {"file": str(file_path.relative_to(PROJECTS_DIR.parent)), "component": None}

    # 提取 <script> 块
    script_match = re.search(r'<script[^>]*>(.*?)</script>', content, re.DOTALL)
    if not script_match:
        return {"file": str(file_path.relative_to(PROJECTS_DIR.parent)), "component": None}

    script = script_match.group(1)
    component_name = Path(file_path).stem
    props = re.findall(r'props?\s*:\s*\{([^}]+)\}', script)
    methods = re.findall(r'(?:function|const)\s+(\w+)\s*\(', script)

    return {
        "file": str(file_path.relative_to(PROJECTS_DIR.parent)),
        "language": "vue",
        "component": component_name,
        "props": props,
        "methods": methods,
    }


def detect_frameworks(project_dir: Path) -> list[str]:
    """根据项目文件结构检测框架（递归全部子目录，跳过 node_modules 等）。"""
    root_files = set()
    for entry in project_dir.rglob("*"):
        if entry.is_dir():
            continue
        if any(part.startswith(".") or part in ("node_modules", "target", "build", "dist", ".git")
               for part in entry.relative_to(project_dir).parts):
            continue
        root_files.add(entry.name)

    found = []
    for framework, signatures in FRAMEWORK_SIGNATURES.items():
        for sig in signatures:
            if sig in root_files or any(f.endswith(sig) for f in root_files):
                found.append(framework)
                break
    return found


def scan_project(project_path: Path) -> dict:
    """扫描单个项目目录。"""
    files = []
    file_count = 0

    for file_path in project_path.rglob("*"):
        if file_path.is_dir():
            continue
        if any(part.startswith(".") or part == "node_modules" or part == "target"
               for part in file_path.parts):
            continue
        if file_path.suffix.lower() not in EXT_LANG:
            continue

        file_count += 1
        suffix = file_path.suffix.lower()

        if suffix == ".java":
            files.append(parse_java_file(file_path))
        elif suffix in (".ts", ".js", ".tsx", ".jsx"):
            files.append(parse_ts_js_file(file_path))
        elif suffix == ".vue":
            files.append(parse_vue_file(file_path))
        else:
            files.append({
                "file": str(file_path.relative_to(PROJECTS_DIR.parent)),
                "language": EXT_LANG.get(suffix, "unknown"),
            })

    # 文件数太多时只保留有结构信息的
    if len(files) > 200:
        files = [f for f in files if "classes" in f or "exports" in f or "component" in f]

    frameworks = detect_frameworks(project_path)

    return {
        "name": project_path.name,
        "path": str(project_path.relative_to(PROJECTS_DIR.parent)),
        "frameworks": frameworks,
        "file_count": file_count,
        "files": files[:200],
    }


def generate_summary(projects: list[dict]) -> str:
    """生成项目概况摘要。"""
    if not projects:
        return "未找到项目文件。请在 projects/ 目录下放置项目代码。"

    parts = []
    for p in projects:
        parts.append(
            f"项目 [{p['name']}]：{p['file_count']} 个文件，"
            f"框架: {', '.join(p['frameworks']) if p['frameworks'] else '未检测到'}"
        )
    return "\n".join(parts)


def main():
    if not PROJECTS_DIR.exists():
        print(f"projects/ 目录不存在，请创建并放入项目代码。")
        write_json("project_index.json", {"projects": {}, "summary": "无项目"})
        return

    projects = []
    for entry in sorted(PROJECTS_DIR.iterdir()):
        if entry.is_dir() and not entry.name.startswith("."):
            projects.append(scan_project(entry))

    summary = generate_summary(projects)
    result = {
        "projects": {p["name"]: p for p in projects},
        "summary": summary,
    }
    write_json("project_index.json", result)
    print(f"[OK] 已索引 {len(projects)} 个项目，共 {sum(p['file_count'] for p in projects)} 个文件")
    print(summary)


if __name__ == "__main__":
    main()
