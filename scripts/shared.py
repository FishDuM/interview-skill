"""共享工具：路径常量、JSON 读写、自动安装依赖。"""
import importlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RESUME_DIR = ROOT / "resume"
DOC_DIR = ROOT / "doc"
PROJECTS_DIR = ROOT / "projects"

# pip 包名 → import 名的映射（不一致时使用）
_PIP_TO_IMPORT = {"PyMuPDF": "fitz"}


def ensure_deps(*pip_names: str) -> None:
    """确保指定的 pip 包已安装，缺失则自动 pip install。"""
    for pip_name in pip_names:
        mod_name = _PIP_TO_IMPORT.get(pip_name, pip_name)
        try:
            importlib.import_module(mod_name)
        except ImportError:
            print(f"[*] 正在安装依赖 [{pip_name}] ...")
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", pip_name, "-q"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            print(f"[OK] [{pip_name}] 安装完成")


def _safe_path(name: str) -> Path:
    """构建 data/ 下的安全路径，防止路径穿越。"""
    path = (DATA_DIR / name).resolve()
    path.relative_to(DATA_DIR.resolve())  # 不在 DATA_DIR 内则抛出 ValueError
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
