"""简历解析器 —— 解析 resume/*.pdf，提取关键信息并生成 STAR 面试题。"""
import sys
from pathlib import Path
from shared import RESUME_DIR, write_json, ensure_deps

ensure_deps("PyMuPDF")
import fitz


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
    lines = [l.strip() for l in lines]  # 保留空行用于段落分割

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
    # 用关键词匹配 + 连续段落边界判断来识别项目
    project_keywords = ["项目", "Project", "PROJECT"]
    project_end_keywords = ["工作经历", "Work Experience", "教育经历", "Education", "技能", "Skills"]
    in_project = False
    project_lines = []
    seen_project_names = set()

    def _flush_project():
        nonlocal project_lines
        if len(project_lines) < 2:
            project_lines = []
            return
        name = project_lines[0][:80]
        # 去重：同名项目只保留第一个
        if name in seen_project_names:
            project_lines = []
            return
        seen_project_names.add(name)
        desc_text = " ".join(project_lines[1:6])[:500]
        tech_stack = [s for s in skill_keywords if s.lower() in desc_text.lower()]
        result["projects"].append({
            "name": name,
            "description": desc_text,
            "tech_stack": tech_stack,
            "star_questions": generate_star_questions(project_lines[0], desc_text),
        })
        project_lines = []

    for line in lines:
        # 遇到新项目行
        if any(kw in line for kw in project_keywords):
            _flush_project()
            in_project = True
            project_lines.append(line)
        # 遇到非空且非项目开关行的段落延续行
        elif in_project and line and not any(kw in line for kw in project_end_keywords):
            project_lines.append(line)
        elif in_project:
            # 遇到空行或下一个章节关键词 → 结束当前项目
            _flush_project()
            in_project = False

    # 尾部 flush：文件结尾可能没有空行且没有章节分隔
    _flush_project()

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

    print(f"[*] 正在解析: {pdf_path.name}")
    text = extract_text_from_pdf(pdf_path)
    resume = parse_resume_fields(text)
    write_json("resume.json", resume)
    print(f"[OK] 简历已解析并保存到 data/resume.json")
    print(resume["summary"])


if __name__ == "__main__":
    main()
