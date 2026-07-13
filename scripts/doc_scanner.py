"""知识库扫描器 —— 扫描 doc/*.{md,txt,pdf}，提取关键词和章节索引。"""
import re
from pathlib import Path
from shared import DOC_DIR, write_json, ensure_deps


def scan_markdown(file_path: Path) -> dict:
    """扫描 Markdown 文件，提取标题层级和关键词。"""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception:
        return {"file": str(file_path.name), "type": "markdown", "sections": [], "keywords": [], "preview": ""}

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
        return {"file": str(file_path.name), "type": "text", "keywords": [], "preview": ""}

    keywords = extract_tech_keywords(content)
    return {
        "file": str(file_path.name),
        "type": "text",
        "keywords": keywords,
        "preview": content[:300],
    }


def scan_pdf(file_path: Path) -> dict:
    """扫描 PDF 文件，提取文本。"""
    ensure_deps("PyMuPDF")
    import fitz
    try:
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
            # 统一转小写去重，避免 "Java" 和 "java" 同时出现
            found.add(m.group(0).lower())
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

        if suffix in (".md", ".markdown", ".MD", ".MARKDOWN"):
            documents.append(scan_markdown(file_path))
        elif suffix in (".txt", ".text", ".TXT", ".TEXT"):
            documents.append(scan_text(file_path))
        elif suffix in (".pdf", ".PDF"):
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
    print(f"[OK] {result['summary']}")


if __name__ == "__main__":
    main()
