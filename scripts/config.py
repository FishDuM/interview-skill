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


def pick(options: list, prompt: str) -> str:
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
        "[bold green][Interview] 面试配置向导[/bold green]\n"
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
    table = Table(title="[Interview] 面试配置摘要", border_style="cyan")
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
    console.print(f"\n[bold green][OK] 配置已保存到 data/config.json[/bold green]")


if __name__ == "__main__":
    main()
