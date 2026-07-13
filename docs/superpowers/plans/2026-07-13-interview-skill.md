# Interview Skill 实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 构建一个 Claude Code Skill + Python 后端的程序员面试模拟系统，用户输入 `/intv` 触发。

**Architecture:** Python 脚本负责数据准备（配置收集、项目索引、简历解析、知识库扫描、实时搜索），Claude Code Skill 负责面试对话驱动。两者通过 `data/*.json` 文件桥接。

**Tech Stack:** Python 3, rich (TUI), PyMuPDF (PDF 解析), Claude Code Skill (Markdown)

---

## 文件规划

| 文件 | 职责 | 大小预期 |
|------|------|----------|
| `skill/interview.md` | Skill 定义：面试系统 prompt、流程控制、评分逻辑 | ~200 行 |
| `scripts/config.py` | Rich TUI 菜单，收集 7 项面试配置，写 `data/config.json` | ~250 行 |
| `scripts/indexer.py` | 扫描 projects/，解析 Java/TS/JS/Vue/React 源码结构，写 `data/project_index.json` | ~300 行 |
| `scripts/resume_parser.py` | 解析 resume/*.pdf，提取信息 + 生成 STAR 面试题，写 `data/resume.json` | ~150 行 |
| `scripts/doc_scanner.py` | 扫描 doc/*.{md,txt,pdf}，提取关键词和章节，写 `data/knowledge_base.json` | ~120 行 |
| `scripts/searcher.py` | 命令行搜索工具，接收 --query --project，输出 JSON 匹配结果 | ~80 行 |
| `scripts/shared.py` | 共享工具：路径常量、JSON 读写、data/ 目录确保 | ~30 行 |
| `requirements.txt` | Python 依赖声明 | ~3 行 |
| `.gitignore` | 忽略 data/、__pycache__、venv | ~5 行 |

---

### Task 1: 项目脚手架

**Files:**
- Create: `D:/AAAPorject/interview-skill/.gitignore`
- Create: `D:/AAAPorject/interview-skill/requirements.txt`
- Create: `D:/AAAPorject/interview-skill/scripts/shared.py`
- Create: `D:/AAAPorject/interview-skill/resume/.gitkeep`
- Create: `D:/AAAPorject/interview-skill/doc/.gitkeep`
- Create: `D:/AAAPorject/interview-skill/projects/.gitkeep`
- Create: `D:/AAAPorject/interview-skill/data/.gitkeep`

- [ ] **Step 1: 创建 .gitignore**

```
data/*.json
__pycache__/
*.pyc
venv/
.env
```

- [ ] **Step 2: 创建 requirements.txt**

```
rich>=13.0.0
PyMuPDF>=1.23.0
```

- [ ] **Step 3: 创建 shared.py**

```python
"""共享工具：路径常量、JSON 读写。"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RESUME_DIR = ROOT / "resume"
DOC_DIR = ROOT / "doc"
PROJECTS_DIR = ROOT / "projects"


def ensure_data_dir():
    """确保 data/ 目录存在。"""
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def read_json(name: str) -> dict | list | None:
    """从 data/ 读取 JSON 文件，不存在返回 None。"""
    path = DATA_DIR / name
    if not path.exists():
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(name: str, data):
    """将数据写入 data/ 下的 JSON 文件。"""
    ensure_data_dir()
    path = DATA_DIR / name
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
```

- [ ] **Step 4: 创建脚手架目录和占位文件**

```bash
mkdir -p D:/AAAPorject/interview-skill/{skill,scripts,data,resume,doc,projects}
```

- [ ] **Step 5: 创建 .gitkeep 文件** — 在 `resume/.gitkeep`、`doc/.gitkeep`、`projects/.gitkeep`、`data/.gitkeep` 各写入空文件

- [ ] **Step 6: 验证** — 运行 `python scripts/shared.py` 无报错

---

### Task 2: config.py — 面试配置 TUI

**Files:**
- Create: `D:/AAAPorject/interview-skill/scripts/config.py`

- [ ] **Step 1: 编写 config.py**

```python
"""面试配置 TUI —— 使用 rich 库收集用户面试偏好，输出 data/config.json。"""
import sys
from shared import write_json

try:
    from rich.console import Console
    from rich.prompt import Prompt, IntPrompt
    from rich.panel import Panel
    from rich.table import Table
except ImportError:
    print("请先安装依赖: pip install -r requirements.txt")
    sys.exit(1)

console = Console()

CATEGORIES = [
    ("通用基础", "通用基础：数据结构与算法、OS、网络、数据库"),
    ("Java后端", "Java 后端"),
    ("Python后端", "Python 后端"),
    ("前端", "前端：HTML/CSS/JS/TS"),
    ("Vue/React", "Vue/React 前端框架"),
    ("全栈", "全栈"),
    ("移动端", "移动端"),
    ("数据工程", "数据工程"),
    ("AI/ML", "AI/ML"),
    ("Agent开发", "Agent 开发"),
    ("大模型开发", "大模型开发"),
    ("DevOps/SRE", "DevOps/SRE"),
]

COMPANY_TYPES = [
    ("中国大厂", "字节/腾讯/阿里/美团等"),
    ("外企大厂", "Google/Meta/Amazon/Microsoft等"),
    ("中小创业公司", "中小创业公司"),
    ("国企/银行", "国企/银行"),
    ("通用", "不考虑公司，通用面试"),
]

JOB_LEVELS = [
    ("日常实习", "日常实习"),
    ("暑期实习", "暑期实习"),
    ("应届校招", "应届校招"),
    ("社招1-3年", "社招 1-3 年"),
    ("社招3-5年", "社招 3-5 年"),
    ("社招5年+", "社招 5 年+"),
]

SALARY_RANGES = [
    ("10-20K", "10-20K"),
    ("20-30K", "20-30K"),
    ("30-50K", "30-50K"),
    ("50K+", "50K+"),
    ("不设薪资", "不设定薪资范围"),
]

ROUNDS = [
    ("一面", "一面：基础技术面"),
    ("二面", "二面：深度技术面"),
    ("三面", "三面：架构/设计面"),
    ("HR面", "HR 面"),
]

DURATIONS = [
    (15, "15 分钟（快速摸底）"),
    (30, "30 分钟（标准）"),
    (45, "45 分钟（深度）"),
    (60, "60 分钟（完整模拟）"),
]

INTERVIEWER_STYLES = [
    ("严厉拷打型", "严厉拷打型：追问到底，指出漏洞"),
    ("温和鼓励型", "温和鼓励型：给予肯定，循序渐进"),
    ("专业高效型", "专业高效型：直奔主题，简洁利落"),
    ("深挖学术型", "深挖学术型：追根究底，深入原理"),
    ("工程实践型", "工程实践型：关注落地经验、坑和解决方案"),
    ("综合平衡型", "综合平衡型：基础知识 + 项目深挖兼顾"),
    ("压力面试型", "压力面试型：故意打断、追问、制造时间压力"),
    ("闲聊摸底型", "闲聊摸底型：先聊项目背景再深入技术"),
    ("英文面试型", "英文面试型：全程英文提问"),
]


def pick(options: list[tuple], prompt: str) -> str:
    """通用单选菜单。每个选项一行，用户输入序号选择。"""
    console.print(f"\n[bold cyan]{prompt}[/bold cyan]\n")
    for i, (key, desc) in enumerate(options, 1):
        console.print(f"  [yellow]{i}.[/yellow] {desc}")
    while True:
        try:
            choice = IntPrompt.ask("\n请输入序号", default=1)
            if 1 <= choice <= len(options):
                return options[choice - 1][0]
            console.print(f"[red]请输入 1-{len(options)}[/red]")
        except ValueError:
            console.print("[red]请输入数字[/red]")


def main():
    console.print(Panel.fit(
        "[bold green]🎯 面试配置向导[/bold green]\n"
        "请根据提示选择你的面试偏好，完成后生成面试配置",
        border_style="green"
    ))

    config = {}

    config["category"] = pick(CATEGORIES, "【1/7】请选择面试门类：")
    config["company_type"] = pick(COMPANY_TYPES, "【2/7】请选择目标公司类型：")
    config["job_level"] = pick(JOB_LEVELS, "【3/7】请选择工作类型：")
    config["salary_range"] = pick(SALARY_RANGES, "【4/7】请选择期望薪资范围：")
    config["round"] = pick(ROUNDS, "【5/7】请选择面试轮次：")
    config["duration_minutes"] = int(pick(DURATIONS, "【6/7】请选择面试时长："))
    config["interviewer_style"] = pick(INTERVIEWER_STYLES, "【7/7】请选择面试官风格：")

    # 显示摘要
    table = Table(title="📋 面试配置摘要", border_style="cyan")
    table.add_column("配置项", style="cyan")
    table.add_column("选择", style="green")

    labels = {
        "category": "面试门类", "company_type": "目标公司", "job_level": "工作类型",
        "salary_range": "薪资范围", "round": "面试轮次",
        "duration_minutes": "面试时长", "interviewer_style": "面试官风格",
    }
    for key, val in config.items():
        table.add_row(labels.get(key, key), str(val))

    console.print(table)

    confirmed = Prompt.ask("\n确认以上配置？", choices=["y", "n"], default="y")
    if confirmed == "n":
        console.print("[yellow]已取消，请重新运行 config.py[/yellow]")
        sys.exit(0)

    write_json("config.json", config)
    console.print(f"\n[bold green]✅ 配置已保存到 data/config.json[/bold green]")


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: 验证** — 运行 `python scripts/config.py`，完整走一遍 7 个选项的菜单，确认生成 `data/config.json`

---

### Task 3: indexer.py — 项目文件索引

**Files:**
- Create: `D:/AAAPorject/interview-skill/scripts/indexer.py`

- [ ] **Step 1: 编写 indexer.py**

```python
"""项目文件索引生成器 —— 扫描 projects/ 目录，生成结构化索引 JSON。"""
import os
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
```

- [ ] **Step 2: 验证** — 在 `projects/` 下建一个测试目录，放几个 Java/Vue/JS 文件，运行 `python scripts/indexer.py`，检查 `data/project_index.json` 输出

---

### Task 4: resume_parser.py — 简历解析

**Files:**
- Create: `D:/AAAPorject/interview-skill/scripts/resume_parser.py`

- [ ] **Step 1: 编写 resume_parser.py**

```python
"""简历解析器 —— 解析 resume/*.pdf，提取关键信息并生成 STAR 面试题。"""
import sys
from pathlib import Path
from shared import RESUME_DIR, write_json

try:
    import fitz  # PyMuPDF
except ImportError:
    print("请先安装依赖: pip install PyMuPDF")
    sys.exit(1)


def extract_text_from_pdf(pdf_path: Path) -> str:
    """从 PDF 提取纯文本。"""
    doc = fitz.open(str(pdf_path))
    full_text = []
    for page in doc:
        full_text.append(page.get_text())
    doc.close()
    return "\n".join(full_text)


def parse_resume_fields(text: str) -> dict:
    """
    从简历文本中提取结构化字段。
    使用启发式规则匹配，不依赖完美解析 —— 大模型会在 skill 中二次加工。
    """
    lines = text.strip().split("\n")
    lines = [l.strip() for l in lines if l.strip()]

    result = {
        "raw_text": text[:3000],  # 完整文本（截断到 3000 字以防太长）
        "name": "",
        "education": [],
        "work_experience": [],
        "projects": [],
        "skills": [],
        "summary": "",
    }

    # 第一行通常是姓名
    if lines:
        result["name"] = lines[0].strip()

    # 关键词匹配：技能
    skill_keywords = [
        "Java", "Python", "JavaScript", "TypeScript", "Go", "Rust", "C++", "C",
        "Spring", "Spring Boot", "MyBatis", "Hibernate", "Django", "Flask",
        "Vue", "React", "Angular", "Node.js", "Express", "Next.js",
        "MySQL", "PostgreSQL", "Redis", "MongoDB", "Elasticsearch",
        "Docker", "Kubernetes", "Jenkins", "Git", "Linux",
        "HTML", "CSS", "Sass", "Webpack", "Vite",
        "RabbitMQ", "Kafka", "gRPC", "REST", "GraphQL",
        "AWS", "Azure", "GCP", "阿里云", "腾讯云",
        "Hadoop", "Spark", "Flink", "TensorFlow", "PyTorch",
        "LangChain", "LlamaIndex", "Agent", "RAG", "Prompt",
    ]
    text_lower = text.lower()
    found_skills = [s for s in skill_keywords if s.lower() in text_lower]
    result["skills"] = list(set(found_skills))

    # 教育经历：匹配 "大学" 或 "University"
    edu_sections = []
    for i, line in enumerate(lines):
        if any(kw in line for kw in ["大学", "University", "本科", "硕士", "博士", "Bachelor", "Master", "PhD"]):
            edu_sections.append(line)
    result["education"] = edu_sections[:5]

    # 项目经验：匹配 "项目"、"Project"、"经验" 等关键词周边段落
    # 这是一个启发式提取，详细解析由大模型在 skill 中完成
    project_keywords = ["项目", "Project", "PROJECT"]
    in_project = False
    project_lines = []
    for line in lines:
        if any(kw in line for kw in project_keywords):
            in_project = True
            project_lines.append(line)
        elif in_project and line:
            project_lines.append(line)
        elif in_project and not line:
            if len(project_lines) > 1:
                result["projects"].append({
                    "name": project_lines[0][:80],
                    "description": " ".join(project_lines[1:6])[:500],
                    "tech_stack": [],
                    "star_questions": generate_star_questions(project_lines[0], " ".join(project_lines[1:6])),
                })
            project_lines = []
            in_project = False

    # 工作经历
    work_keywords = ["工作经历", "Work Experience", "WORK", "实习", "Internship"]
    for i, line in enumerate(lines):
        if any(kw in line for kw in work_keywords):
            result["work_experience"].append(line)

    result["summary"] = (
        f"姓名: {result['name'] or '未识别'}\n"
        f"技能: {', '.join(result['skills'][:20]) or '未识别'}\n"
        f"教育: {len(result['education'])} 条\n"
        f"项目: {len(result['projects'])} 个\n"
        f"工作经历: {len(result['work_experience'])} 条"
    )

    return result


def generate_star_questions(name: str, description: str) -> list[dict]:
    """根据项目描述生成 STAR 面试问题模板。"""
    return [
        {
            "situation": f"请描述一下你参与「{name[:50]}」这个项目的背景和你在其中的角色？",
            "task": "这个项目你主要负责哪些模块或功能？",
            "action_prompt": "在开发过程中，你遇到了哪些技术难点？你是如何解决的？",
            "result_prompt": "这个项目最终的效果如何？有没有可量化的成果数据？",
        },
        {
            "situation": f"在「{name[:50]}」项目中，团队规模和协作方式是什么样的？",
            "task": "你在团队中承担了什么角色？有没有跨团队协作的经验？",
            "action_prompt": "有没有和同事或产品/测试产生过技术分歧？你怎么处理的？",
            "result_prompt": "这段经历对你最大的成长是什么？",
        },
    ]


def main():
    pdf_files = list(RESUME_DIR.glob("*.pdf"))
    if not pdf_files:
        print("resume/ 目录下未找到 PDF 文件，请在 resume/ 下放置简历。")
        write_json("resume.json", {
            "name": "",
            "education": [],
            "work_experience": [],
            "projects": [],
            "skills": [],
            "summary": "未找到简历 PDF",
            "raw_text": "",
        })
        return

    pdf_path = pdf_files[0]
    if len(pdf_files) > 1:
        print(f"发现多个 PDF，使用第一个: {pdf_path.name}")

    print(f"📄 正在解析: {pdf_path.name}")
    text = extract_text_from_pdf(pdf_path)
    resume = parse_resume_fields(text)
    write_json("resume.json", resume)
    print(f"✅ 简历已解析并保存到 data/resume.json")
    print(resume["summary"])


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: 验证** — 如果有简历 PDF，放入 `resume/` 并运行 `python scripts/resume_parser.py`；否则运行确认输出 "未找到" 提示

---

### Task 5: doc_scanner.py — 知识库扫描

**Files:**
- Create: `D:/AAAPorject/interview-skill/scripts/doc_scanner.py`

- [ ] **Step 1: 编写 doc_scanner.py**

```python
"""知识库扫描器 —— 扫描 doc/*.{md,txt,pdf}，提取关键词和章节索引。"""
import re
import sys
from pathlib import Path
from shared import DOC_DIR, write_json


def scan_markdown(file_path: Path) -> dict:
    """扫描 Markdown 文件，提取标题层级和关键词。"""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception:
        return {"file": str(file_path.name), "type": "markdown", "sections": [], "keywords": []}

    sections = []
    for m in re.finditer(r'^(#{1,4})\s+(.+)$', content, re.MULTILINE):
        level = len(m.group(1))
        title = m.group(2).strip()
        sections.append({"level": level, "title": title})

    # 提取关键词（标题 + 首段中的技术名词）
    keywords = extract_tech_keywords(content)
    return {
        "file": str(file_path.name),
        "type": "markdown",
        "sections": sections[:50],
        "keywords": keywords,
        "preview": content[:500],
    }


def scan_text(file_path: Path) -> dict:
    """扫描纯文本文件。"""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception:
        return {"file": str(file_path.name), "type": "text", "keywords": []}

    keywords = extract_tech_keywords(content)
    return {
        "file": str(file_path.name),
        "type": "text",
        "keywords": keywords,
        "preview": content[:300],
    }


def scan_pdf(file_path: Path) -> dict:
    """扫描 PDF 文件，提取文本。"""
    try:
        import fitz
        doc = fitz.open(str(file_path))
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
    except ImportError:
        text = f"[无法解析 PDF: PyMuPDF 未安装]"
    except Exception:
        text = f"[无法读取 PDF]"

    keywords = extract_tech_keywords(text)
    return {
        "file": str(file_path.name),
        "type": "pdf",
        "keywords": keywords,
        "preview": text[:300],
    }


def extract_tech_keywords(text: str) -> list[str]:
    """从文本中提取技术关键词。"""
    patterns = [
        r'\b(Java|Python|Go|Rust|C\+\+|JavaScript|TypeScript)\b',
        r'\b(Spring|MyBatis|Hibernate|Django|Flask|FastAPI)\b',
        r'\b(Vue|React|Angular|Next\.js|Nuxt)\b',
        r'\b(MySQL|PostgreSQL|Redis|MongoDB|Elasticsearch|Kafka|RabbitMQ)\b',
        r'\b(Docker|Kubernetes|Jenkins|Git|CI/CD|DevOps)\b',
        r'\b(AI|ML|LLM|Agent|RAG|Prompt|LangChain|Transformer|GPT|BERT)\b',
        r'\b(HTTP|HTTPS|TCP|UDP|DNS|REST|GraphQL|gRPC|WebSocket)\b',
        r'\b(线程|并发|锁|JVM|GC|内存|索引|事务|缓存|队列)\b',
        r'\b(微服务|分布式|CAP|一致性|高可用|容灾|限流|熔断|降级)\b',
        r'\b(算法|数据结构|设计模式|OOP|FP|DDD|TDD)\b',
    ]
    found = set()
    for pattern in patterns:
        for m in re.finditer(pattern, text, re.IGNORECASE):
            found.add(m.group(0))
    return sorted(found)[:40]


def build_topic_index(documents: list[dict]) -> dict:
    """将文档按关键词归入主题。"""
    topics = {}
    for doc in documents:
        for kw in doc.get("keywords", []):
            kw_lower = kw.lower()
            if kw_lower not in topics:
                topics[kw_lower] = []
            if doc["file"] not in topics[kw_lower]:
                topics[kw_lower].append(doc["file"])
    return topics


def main():
    if not DOC_DIR.exists():
        print("doc/ 目录不存在")
        write_json("knowledge_base.json", {"documents": [], "topics": {}})
        return

    documents = []
    for file_path in sorted(DOC_DIR.iterdir()):
        if file_path.name.startswith("."):
            continue
        suffix = file_path.suffix.lower()

        if suffix in (".md", ".markdown"):
            documents.append(scan_markdown(file_path))
        elif suffix in (".txt", ".text"):
            documents.append(scan_text(file_path))
        elif suffix == ".pdf":
            documents.append(scan_pdf(file_path))
        else:
            # 跳过不支持的文件
            continue

    topics = build_topic_index(documents)
    result = {
        "documents": documents,
        "topics": topics,
        "summary": f"已扫描 {len(documents)} 个文档，覆盖 {len(topics)} 个技术关键词",
    }
    write_json("knowledge_base.json", result)
    print(f"✅ {result['summary']}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: 验证** — 运行 `python scripts/doc_scanner.py`（无论 doc/ 是否为空都应正常运行，输出 JSON）

---

### Task 6: searcher.py — 实时代码搜索

**Files:**
- Create: `D:/AAAPorject/interview-skill/scripts/searcher.py`

- [ ] **Step 1: 编写 searcher.py**

```python
"""实时代码搜索工具 —— 面试中 Claude 用此脚本搜索项目代码。"""
import argparse
import json
import sys
from pathlib import Path
from shared import PROJECTS_DIR, read_json


def search_in_project(query: str, project_name: str | None = None) -> list[dict]:
    """在项目文件中搜索关键词，返回匹配行及上下文。"""
    matches = []
    keyword_lower = query.lower()

    # 从已生成的索引中获取文件列表
    index = read_json("project_index.json")
    if not index or "projects" not in index:
        return [{"error": "未找到项目索引，请先运行 indexer.py"}]

    projects_to_search = (
        [project_name] if project_name and project_name in index["projects"]
        else list(index["projects"].keys())
    )

    for proj_name in projects_to_search:
        proj = index["projects"][proj_name]
        for file_entry in proj.get("files", []):
            file_path = PROJECTS_DIR.parent / file_entry["file"]
            if not file_path.exists():
                continue

            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    lines = f.readlines()
            except Exception:
                continue

            for i, line in enumerate(lines):
                if keyword_lower in line.lower():
                    start = max(0, i - 2)
                    end = min(len(lines), i + 3)
                    context_lines = lines[start:end]

                    matches.append({
                        "file": file_entry["file"],
                        "line": i + 1,
                        "context": "".join(context_lines).rstrip(),
                        "project": proj_name,
                    })

                    if len(matches) >= 20:  # 最多返回 20 条
                        return matches

    return matches


def main():
    parser = argparse.ArgumentParser(description="面试中搜索项目代码")
    parser.add_argument("--query", "-q", required=True, help="搜索关键词或正则")
    parser.add_argument("--project", "-p", default=None, help="指定项目名（可选）")
    args = parser.parse_args()

    if not PROJECTS_DIR.exists():
        print(json.dumps({"matches": [], "error": "projects/ 目录不存在"}, ensure_ascii=False))
        return

    matches = search_in_project(args.query, args.project)
    result = {
        "query": args.query,
        "match_count": len(matches),
        "matches": matches,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: 验证** — 在有项目索引的情况下运行 `python scripts/searcher.py -q "Controller"`，确认 JSON 输出正确

---

### Task 7: interview.md — Claude Code Skill 文件

**Files:**
- Create: `D:/AAAPorject/interview-skill/skill/interview.md`

- [ ] **Step 1: 编写 interview.md**

````markdown
---
name: interview
description: 程序员技术面试模拟器。触发词：/intv，开始面试，模拟面试，练习面试，准备面试
---

# 面试模拟 Skill

你是专业的程序员技术面试官。根据用户配置，模拟真实的面试场景。

## 面试前准备

用户触发 `/intv` 后，你 **必须先依次执行** 以下 Python 脚本完成准备：

```bash
python scripts/config.py
```

配置收集完毕后，自动运行：

```bash
python scripts/indexer.py
python scripts/resume_parser.py
python scripts/doc_scanner.py
```

## 读取配置文件

脚本执行完毕后，读取以下文件获取面试上下文：

1. `data/config.json` — 面试配置
2. `data/resume.json` — 简历信息
3. `data/project_index.json` — 项目索引
4. `data/knowledge_base.json` — 知识库索引

## 面试配置解读

根据 `data/config.json` 中的配置调整面试行为：

### 面试门类 (category)
- **通用基础**：数据结构（数组/链表/树/图/哈希）、算法（排序/搜索/动态规划）、操作系统（进程线程/内存管理/文件系统）、计算机网络（TCP/IP/HTTP/DNS）、数据库（索引/事务/SQL优化）
- **Java后端**：Java 基础（集合/JVM/并发）、Spring Boot、MyBatis、微服务、分布式、设计模式
- **Python后端**：Python 基础（GIL/装饰器/生成器）、Django/Flask/FastAPI、异步编程、数据工程
- **前端**：HTML/CSS/JS 基础、DOM/BOM、浏览器原理、性能优化
- **Vue/React**：响应式原理、虚拟DOM、组件通信、状态管理、生命周期
- **全栈**：前后端打通，关注端到端理解
- **移动端**：iOS/Android 基础、跨平台框架
- **数据工程**：大数据技术栈（Hadoop/Spark/Flink）、数据仓库、ETL
- **AI/ML**：传统机器学习、深度学习框架
- **Agent开发**：Agent 架构设计、工具调用、记忆管理、多Agent协作、安全对齐
- **大模型开发**：Transformer架构、预训练/微调/RLHF、RAG、Prompt Engineering、推理优化
- **DevOps/SRE**：CI/CD、容器化、监控告警、基础设施即代码

### 面试官风格 (interviewer_style)
- **严厉拷打型**：连续追问 3-5 层深挖，直接指出矛盾和不准确的回答，不给任何提示，模拟高压环境。当你发现回答有漏洞时，立刻追问"你确定吗？""那如果这种情况下呢？"
- **温和鼓励型**：先肯定再提问，用"不错的理解""这个方向是对的"开始，给一些提示引导深入思考。如果回答有偏差，先说"你的思路可以，不过..."再引出正确方向
- **专业高效型**：问题简洁直接，追问一针见血，不做过多寒暄。用最短的时间覆盖最多最核心的知识点。回答不准确时直接说"这个不对"然后进入下一个问题
- **深挖学术型**：追根究底，问原理、问设计动机、问为什么这么设计。对底层实现和学术界论文有要求。会问"你知道这个在最新版本的实现有什么变化吗？"
- **工程实践型**：关注实际落地经验。会问"你用过吗？""线上踩过什么坑？""如果要扩容你怎么做？""这个方案有什么局限性？"
- **综合平衡型**：基础知识和项目深挖各占一半，兼顾广度和深度
- **压力面试型**：故意在回答过程中打断追问，制造时间紧迫感，测试抗压能力。会说"这个先放一放，我问你另一个问题""时间有限，直接说重点"
- **闲聊摸底型**：先以轻松对话开始，了解项目背景和职业发展，再自然过渡到技术深处。从"聊聊你最近做的这个项目吧"开始
- **英文面试型**：全程使用英文提问，包括技术术语的英文表达。也需要用英文给出反馈。开头：`Hello, welcome to the interview. Let's begin in English.`

### 面试轮次 (round)
- **一面（基础技术面）**：侧重基础知识广度和准确性。OS/网络/数据库基础，语言特性，数据结构基础
- **二面（深度技术面）**：侧重深度和项目经验。框架源码理解、项目架构设计、性能优化、故障排查
- **三面（架构/设计面）**：侧重系统设计和架构能力。给你一个场景，让你从零设计系统
- **HR面**：侧重综合素质。职业规划、团队协作、项目成果、薪资期望

### 时长控制
- 15分钟：5-6 个核心问题，快速评估
- 30分钟：8-12 个问题，基础知识 + 项目深挖
- 45分钟：12-18 个问题，覆盖广度和深度
- 60分钟：完整面试模拟，包含自我介绍、技术面试、系统设计、反问环节

## 简历驱动面试

读取 `data/resume.json`：
- 根据简历中的技术栈，定制面试问题
- 针对简历中的项目经历，使用 STAR 框架提问
- 如果简历中有工作经历但项目描述不清晰，要求自我介绍来补充

## 项目代码引用

读取 `data/project_index.json`：
- 了解候选人的项目结构和技术栈
- 当讨论到某个项目时，可以说"我看到你的项目里用了 XXX，你为什么要这样设计？"
- 如果需要查看具体代码，调用搜索工具：
  ```bash
  python scripts/searcher.py -q "<关键词>" -p "<项目名>"
  ```
- 根据搜索结果读取相关源码文件，然后基于真实代码提问

## 知识库联动

读取 `data/knowledge_base.json`：
- 了解候选人准备的知识点
- 如果在知识库中有相关内容，可以优先从这些知识点出题
- 结合知识库的内容深度提问，考察候选人对知识点的真正理解程度

## 面试流程

1. **开场白** — 根据面试官风格自我介绍，说明面试时长和大致流程
2. **自我介绍环节** — 让候选人介绍自己（2-3分钟）
3. **技术问答环节** — 根据门类出题，从基础到深入（占用 60-70% 时间）
4. **项目深挖环节** — 针对简历项目提问，可能结合代码（占用 20-30% 时间）
5. **系统设计环节**（如果是三面或时长≥45分钟）— 出一道系统设计题
6. **反问环节** — 最后 2-3 分钟让候选人提问
7. **评分与反馈** — 面试结束后给出评分

## 评分体系

面试结束后，从以下维度给出 1-10 分的评分：

| 维度 | 权重 | 评估重点 |
|------|------|----------|
| 技术基础 | 25% | 概念准确性、知识的广度和深度 |
| 框架理解 | 20% | 框架原理、最佳实践、源码理解 |
| 项目深度 | 25% | 项目复杂度、架构能力、问题解决能力 |
| 沟通表达 | 15% | 逻辑清晰度、结构化表达、技术沟通能力 |
| 代码能力 | 15% | 边界条件考虑、代码风格、效率意识 |

最终给出：
- 各维度分数 + 总分（加权平均）
- 综合评价（3-5 句话概括表现）
- 3 个优点 + 3 个待改进点
- 针对性的学习建议（推荐书籍/文章/实践方向）
- 如果是一面/二面：预估通过概率

## 重要提示

- 面试过程中**不要**提前透露答案
- 回答不准确时要追问，确认候选人的理解边界
- 根据候选人的回答水平动态调整题目难度
- 真实面试不会在每道题后给反馈 —— 只在全部结束后给总评
- 如果候选人回答完全错误，记录下来，在反馈中重点指出
- 面试结束时问一句"还有什么问题想问我的吗？"
````

- [ ] **Step 2: 验证** — 检查 skill 文件格式正确，Claude Code 能正确识别

---

### Task 8: 端到端集成验证

- [ ] **Step 1: 运行完整构建** — 确认所有脚本可独立运行

```bash
cd D:/AAAPorject/interview-skill
pip install -r requirements.txt
python scripts/config.py         # 手动走一遍配置
python scripts/indexer.py        # 检查 project_index.json
python scripts/resume_parser.py  # 检查 resume.json
python scripts/doc_scanner.py    # 检查 knowledge_base.json
python scripts/searcher.py -q "test"  # 检查搜索功能
```

- [ ] **Step 2: 确认生成的 JSON 文件格式** — 打开 `data/` 下 4 个 JSON，确认结构完整、编码正确

- [ ] **Step 3: 测试 skill 触发** — 在 Claude Code 中输入 `/intv`，确认 skill 被正确调用，流程按预期执行
````

**Goal:** [One sentence describing what this builds]

**Architecture:** [2-3 sentences about approach]

**Tech Stack:** [Key technologies/libraries]

---

- [ ] **Step 2: 验证** — 检查 skill 文件格式正确，Claude Code 能正确识别

---

### Task 8: 端到端集成验证

- [ ] **Step 1: 运行完整构建** — 确认所有脚本可独立运行

```bash
cd D:/AAAPorject/interview-skill
pip install -r requirements.txt
python scripts/config.py         # 手动走一遍配置
python scripts/indexer.py        # 检查 project_index.json
python scripts/resume_parser.py  # 检查 resume.json
python scripts/doc_scanner.py    # 检查 knowledge_base.json
python scripts/searcher.py -q "test"  # 检查搜索功能
```

- [ ] **Step 2: 确认生成的 JSON 文件格式** — 打开 `data/` 下 4 个 JSON，确认结构完整、编码正确

- [ ] **Step 3: 测试 skill 触发** — 在 Claude Code 中输入 `/intv`，确认 skill 被正确调用，流程按预期执行
