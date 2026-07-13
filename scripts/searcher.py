"""实时代码搜索工具 —— 面试中 Claude 用此脚本搜索项目代码。"""
import argparse
import json
from shared import PROJECTS_DIR, read_json


def search_in_project(query: str, project_name: str | None = None) -> list[dict]:
    """在项目文件中搜索关键词，返回匹配行及上下文。"""
    matches = []
    keyword_lower = query.lower()

    # 从已生成的索引中获取文件列表
    index = read_json("project_index.json")
    if not index or "projects" not in index:
        return []  # 返回空列表让调用方通过 match_count: 0 判断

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
                    end = min(len(lines), i + 4)
                    context_lines = lines[start:end]

                    matches.append({
                        "file": file_entry["file"],
                        "line": i + 1,
                        "context": "".join(context_lines).rstrip(),
                        "project": proj_name,
                    })

                    if len(matches) >= 20:
                        break  # 只跳出内层文件循环
            if len(matches) >= 20:
                break  # 跳出项目循环，不再搜索后续项目

    return matches


def main():
    parser = argparse.ArgumentParser(description="面试中搜索项目代码")
    parser.add_argument("--query", "-q", required=True, help="搜索关键词")
    parser.add_argument("--project", "-p", default=None, help="指定项目名（可选）")
    args = parser.parse_args()

    if not PROJECTS_DIR.exists():
        print(json.dumps({"matches": [], "match_count": 0, "error": "projects/ 目录不存在"}, ensure_ascii=False, indent=2))
        return

    matches = search_in_project(args.query, args.project)
    result = {
        "query": args.query,
        "match_count": len(matches),
        "matches": matches,
    }
    if not matches:
        result["error"] = "未找到匹配结果，请确认项目已通过 indexer.py 索引"
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
