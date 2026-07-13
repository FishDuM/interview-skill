"""共享工具：路径常量、JSON 读写。"""
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RESUME_DIR = ROOT / "resume"
DOC_DIR = ROOT / "doc"
PROJECTS_DIR = ROOT / "projects"


def _safe_path(name: str) -> Path:
    """构建 data/ 下的安全路径，防止路径穿越。"""
    path = (DATA_DIR / name).resolve()
    if not str(path).startswith(str(DATA_DIR.resolve())):
        raise ValueError(f"路径穿越检测: {name}")
    return path


def ensure_data_dir():
    """确保 data/ 目录存在。"""
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def read_json(name: str) -> dict | list | None:
    """从 data/ 读取 JSON 文件，不存在返回 None。"""
    path = _safe_path(name)
    if not path.exists():
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(name: str, data: Any) -> None:
    """将数据写入 data/ 下的 JSON 文件。"""
    ensure_data_dir()
    path = _safe_path(name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
