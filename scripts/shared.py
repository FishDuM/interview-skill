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
