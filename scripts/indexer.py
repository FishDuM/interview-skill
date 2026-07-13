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

# 框架检测关键词
FRAMEWORK_SIGNATURES = {
    "spring-boot": ["pom.xml", "build.gradle", "application.properties", "application.yml"],
    "spring": ["pom.xml", "build.gradle"],
    "mybatis": ["mybatis-config.xml", "mapper"],
    "vue": ["vue.config.js", "vite.config", "package.json"],
    "react": ["package.json"],
    "next.js": ["next.config", "package.json"],
    "express": ["package.json"],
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
    # 匹配 class/interface/enum 声明
    for m in re.finditer(
        r'(?:public\s+)?(?:abstract\s+)?(?:static\s+)?(class|interface|enum)\s+(\w+)',
        content
    ):
        class_type = m.group(1)
        class_name = m.group(2)
        methods = re.findall(r'(?:public|private|protected)\s+\w+\s+(\w+)\s*\(', content)
        classes.append({
            "name": class_name,
            "type": class_type,
            "methods": list(set(methods))[:30],  # 去重 + 截断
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
    """根据项目文件结构检测框架。"""
    found = []
    for framework, signatures in FRAMEWORK_SIGNATURES.items():
        for sig in signatures:
            if list(project_dir.rglob(sig)):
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
    print(f"✅ 已索引 {len(projects)} 个项目，共 {sum(p['file_count'] for p in projects)} 个文件")
    print(summary)


if __name__ == "__main__":
    main()
