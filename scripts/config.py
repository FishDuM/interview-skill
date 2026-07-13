"""面试配置向导 —— 使用 stdio 交互式收集面试偏好，输出 data/config.json。"""
import sys
from shared import write_json

CATEGORIES = [
    ("1", "通用基础：数据结构与算法、OS、网络、数据库"),
    ("2", "Java 后端"),
    ("3", "Python 后端"),
    ("4", "前端：HTML/CSS/JS/TS"),
    ("5", "Vue/React 前端框架"),
    ("6", "全栈"),
    ("7", "移动端"),
    ("8", "数据工程"),
    ("9", "AI/ML"),
    ("10", "Agent 开发"),
    ("11", "大模型开发"),
    ("12", "DevOps/SRE"),
]

COMPANY_TYPES = [
    ("1", "字节/腾讯/阿里/美团等"),
    ("2", "Google/Meta/Amazon/Microsoft等"),
    ("3", "中小创业公司"),
    ("4", "国企/银行"),
    ("5", "不考虑公司，通用面试"),
]

JOB_LEVELS = [
    ("1", "日常实习"),
    ("2", "暑期实习"),
    ("3", "应届校招"),
    ("4", "社招 1-3 年"),
    ("5", "社招 3-5 年"),
    ("6", "社招 5 年+"),
]

SALARY_RANGES = [
    ("1", "10-20K"),
    ("2", "20-30K"),
    ("3", "30-50K"),
    ("4", "50K+"),
    ("5", "不设定薪资范围"),
]

ROUNDS = [
    ("1", "一面：基础技术面"),
    ("2", "二面：深度技术面"),
    ("3", "三面：架构/设计面"),
    ("4", "HR 面"),
]

DURATIONS = [
    ("1", "15 分钟（快速摸底）"),
    ("2", "30 分钟（标准）"),
    ("3", "45 分钟（深度）"),
    ("4", "60 分钟（完整模拟）"),
]

INTERVIEWER_STYLES = [
    ("1", "严厉拷打型：追问到底，指出漏洞"),
    ("2", "温和鼓励型：给予肯定，循序渐进"),
    ("3", "专业高效型：直奔主题，简洁利落"),
    ("4", "深挖学术型：追根究底，深入原理"),
    ("5", "工程实践型：关注落地经验、坑和解决方案"),
    ("6", "综合平衡型：基础知识 + 项目深挖兼顾"),
    ("7", "压力面试型：故意打断、追问、制造时间压力"),
    ("8", "闲聊摸底型：先聊项目背景再深入技术"),
    ("9", "英文面试型：全程英文提问"),
]

_DURATION_MAP = {"1": 15, "2": 30, "3": 45, "4": 60}


def pick(options: list[tuple[str, str]], prompt: str) -> str:
    """通用单选菜单。用户输入数字选择。"""
    print(f"\n{'=' * 50}")
    print(f"  {prompt}")
    print(f"{'=' * 50}")
    for key, desc in options:
        print(f"  [{key}] {desc}")
    while True:
        choice = input("\n请输入序号: ").strip()
        keys = [k for k, _ in options]
        if choice in keys:
            return choice
        print(f"请输入 {'/'.join([k for k, _ in options])} 之一")


def _label(key: str, options: list[tuple[str, str]]) -> str:
    """将选择的 key 转回中文描述。"""
    for k, desc in options:
        if k == key:
            return desc.split("：")[0] if "：" in desc else desc.split("）")[0] + "）"
    return key


def main():
    print()
    print("=" * 50)
    print("  [Interview] 面试配置向导")
    print("  请根据提示选择你的面试偏好，完成后生成面试配置")
    print("=" * 50)

    config = {}

    c = pick(CATEGORIES, "[1/7] 请选择面试门类：")
    config["category"] = _label(c, CATEGORIES)

    c = pick(COMPANY_TYPES, "[2/7] 请选择目标公司类型：")
    config["company_type"] = _label(c, COMPANY_TYPES)

    c = pick(JOB_LEVELS, "[3/7] 请选择工作类型：")
    config["job_level"] = _label(c, JOB_LEVELS)

    c = pick(SALARY_RANGES, "[4/7] 请选择期望薪资范围：")
    config["salary_range"] = _label(c, SALARY_RANGES)

    c = pick(ROUNDS, "[5/7] 请选择面试轮次：")
    config["round"] = _label(c, ROUNDS)

    c = pick(DURATIONS, "[6/7] 请选择面试时长：")
    config["duration_minutes"] = _DURATION_MAP[c]

    c = pick(INTERVIEWER_STYLES, "[7/7] 请选择面试官风格：")
    config["interviewer_style"] = _label(c, INTERVIEWER_STYLES)

    # 显示摘要
    labels = {
        "category": "面试门类", "company_type": "目标公司", "job_level": "工作类型",
        "salary_range": "薪资范围", "round": "面试轮次",
        "duration_minutes": "面试时长", "interviewer_style": "面试官风格",
    }
    print()
    print("-" * 50)
    print("  面试配置摘要")
    print("-" * 50)
    for key, val in config.items():
        print(f"  {labels.get(key, key):　<10} {val}")
    print("-" * 50)

    confirmed = input("\n确认以上配置？(y/n) [y]: ").strip().lower()
    if confirmed == "n":
        print("已取消，请重新运行 config.py")
        sys.exit(0)

    write_json("config.json", config)
    print(f"\n[OK] 配置已保存到 data/config.json")


if __name__ == "__main__":
    main()
