# Interview Skill

**技术面试模拟器 · AI 驱动的全定制化面试演练平台**

<p align="center">
  <a href="README.en.md">English</a>
  &nbsp;|&nbsp;
  <a href="README.ja.md">日本語</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue" alt="Python"> <img src="https://img.shields.io/badge/Claude%20Code-Skill-purple" alt="Claude Code Skill"> <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
</p>

---

## 项目概述

Interview Skill 是一个基于 **Claude Code** 的程序员技术面试模拟器。它整合你的**简历、项目代码和知识库**，让 AI 扮演专业面试官，提供高度真实感、完全定制化的技术面试模拟。

不同于普通的八股文问答工具，Interview Skill 能做到：

- **基于你的简历提问** — 解析 PDF 简历，针对你的项目经历用 STAR 框架追问
- **基于你的代码提问** — 索引你的项目源码，面试官能直接引用真实代码追问"你为什么在这里用这种写法？"
- **基于你的知识库提问** — 把你准备的面试资料纳入出题范围，考察你是否真正理解
- **9 种面试官人格** — 从高压拷打到温和引导，模拟不同公司的面试风格

---

## 核心特性

| 特性 | 说明 |
|------|------|
| **7 维面试配置** | 门类(12种) · 公司类型 · 工作类型 · 薪资范围 · 面试轮次 · 时长 · 面试官风格(9种) |
| **简历驱动** | 自动解析 PDF 简历，提取技术栈和项目经历，生成 STAR 框架追问 |
| **项目代码索引** | 自动扫描 Java/JS/TS/Vue/React 项目，生成结构化索引，支持代码级提问 |
| **知识库联动** | 扫描 doc/ 下的 md/txt/pdf，按技术关键词索引，优先出你准备过的题 |
| **实时代码搜索** | 面试中实时检索源码，精准追问实现细节 |
| **动态难度适配** | 根据回答水平自动调整题目难度，真实还原面试节奏 |
| **五维评分体系** | 面试结束后给出结构化评分和针对性学习建议 |

---

## 一键交付

将下方代码块**完整复制**后发送给 Claude，Claude 将自动从 GitHub 仓库拉取并配置好完整的面试模拟环境：

<pre><code>请帮我完成以下操作：

1. 克隆 GitHub 仓库到当前目录：
   ```
   git clone https://github.com/FishDuM/interview-skill.git .
   ```

2. 安装 Python 依赖：
   ```
   pip install -r requirements.txt
   ```

3. 查看项目 README 了解使用方法，然后告诉我：
   - 项目已就绪
   - 需要将简历 PDF 放入 resume/
   - 需要将知识库文档放入 doc/
   - 需要将项目代码放入 projects/
   - 在 Claude Code 中输入 /intv 开始面试
</code></pre>

---

## 手动安装

### 前置要求

- Python 3.8+
- Claude Code（推荐）或其他 Claude 客户端

### 安装步骤

```bash
# 1. 克隆仓库
git clone https://github.com/your-username/interview-skill.git
cd interview-skill

# 2. 准备材料
#    将简历 PDF 放入 resume/
#    将面试知识库文档放入 doc/
#    将项目代码放入 projects/

# 3. 在 Claude Code 中输入
/intv
```

> **无需手动安装 Python 依赖。** 所有依赖（PyMuPDF）在脚本首次运行时自动安装。

---

## 使用流程

### 首次使用

1. 在 Claude Code 中输入 `/intv`
2. 跟随交互式向导完成 7 步面试配置
3. Claude 自动运行脚本完成简历解析、项目索引和知识库扫描
4. 面试开始

### 面试流程

```
开场白 ──▶ 自我介绍 ──▶ 技术问答 ──▶ 项目深挖 ──▶ 系统设计 ──▶ 反问 ──▶ 评分反馈
                        (60-70%)    (20-30%)   ║
                                                ╚═ 三面或 ≥45分钟时启用
```

### 后续使用

- 修改简历 / 项目代码 / 知识库后，重新输入 `/intv` 即可自动更新
- 如需更改面试配置，重新运行 `/intv` 进入配置向导

---

## 配置详解

### 面试门类

| 门类 | 考察重点 |
|------|----------|
| **通用基础** | 数据结构与算法、操作系统、计算机网络、数据库 |
| **Java 后端** | Java 集合/JVM/并发、Spring Boot、MyBatis、微服务 |
| **Python 后端** | Python 特性、Django/Flask/FastAPI、异步编程 |
| **前端** | HTML/CSS/JS、DOM/BOM、浏览器原理、性能优化 |
| **Vue/React** | 响应式原理、虚拟 DOM、组件通信、状态管理 |
| **全栈** | 前后端打通，端到端理解 |
| **移动端** | iOS/Android 基础、跨平台框架 |
| **数据工程** | Hadoop/Spark/Flink、数据仓库、ETL |
| **AI/ML** | 传统机器学习、深度学习 |
| **Agent 开发** | Agent 架构、工具调用、多 Agent 协作 |
| **大模型开发** | Transformer、微调/RLHF、RAG、Prompt Engineering |
| **DevOps/SRE** | CI/CD、容器化、监控、基础设施即代码 |

### 面试官风格

| 风格 | 行为特点 |
|------|----------|
| **严厉拷打型** | 连续追问 3-5 层深挖，直接指出漏洞，不给提示 |
| **温和鼓励型** | 先肯定再提问，给予引导，循序渐进 |
| **专业高效型** | 直奔主题，一针见血，不做寒暄 |
| **深挖学术型** | 追根究底，问设计动机，关注底层原理 |
| **工程实践型** | 关注落地经验、线上坑和解决方案 |
| **综合平衡型** | 广度与深度兼顾，基础与项目各半 |
| **压力面试型** | 故意打断追问，制造时间紧迫感 |
| **闲聊摸底型** | 从项目背景聊起，自然过渡到技术深处 |
| **英文面试型** | 全程英文提问，技术术语英文表达 |

### 面试轮次

| 轮次 | 侧重点 |
|------|--------|
| 一面 | 基础知识广度和准确性 |
| 二面 | 项目深度、框架源码、性能优化 |
| 三面 | 系统设计、架构能力 |
| HR 面 | 职业规划、团队协作、薪资期望 |

---

## 评分体系

面试结束后从五个维度给出 1-10 分评分：

| 维度 | 权重 | 评估重点 |
|------|------|----------|
| 技术基础 | 25% | 概念准确性、知识广度与深度 |
| 框架理解 | 20% | 框架原理、最佳实践、源码理解 |
| 项目深度 | 25% | 项目复杂度、架构能力、问题解决 |
| 沟通表达 | 15% | 逻辑清晰度、结构化表达 |
| 代码能力 | 15% | 边界条件、代码风格、效率意识 |

最终输出：各维度分数 + 加权总分 + 综合评价 + 优点(3) + 改进点(3) + 学习建议 + 通过概率预估

---

## 目录结构

```
interview-skill/
├── skill/
│   └── interview.md              # Skill 定义 — 面试官 AI 的核心 prompt
├── scripts/
│   ├── config.py                 # 面试配置向导（交互式，无外部依赖）
│   ├── indexer.py                # 项目文件索引生成器
│   ├── resume_parser.py          # PDF 简历解析 + STAR 问题生成
│   ├── doc_scanner.py            # 知识库扫描器
│   ├── searcher.py               # 实时代码搜索工具（面试中调用）
│   └── shared.py                 # 共享工具（路径常量、JSON 读写、自动安装）
├── data/                         # 生成的 JSON 数据（自动生成，无需手动操作）
├── resume/                       # 放置你的简历 PDF
├── doc/                          # 放置面试知识库文档（md/txt/pdf）
├── projects/                     # 放置你的项目代码
└── requirements.txt              # Python 依赖
```

---

## 技术栈

| 组件 | 技术 |
|------|------|
| 配置交互 | Python 3（stdlib，零外部依赖） |
| PDF 解析 | PyMuPDF（自动安装） |
| 对话引擎 | Claude Code Skill |
| 数据交换 | JSON |

---

## 常见问题

### 需要手动安装 Python 依赖吗？

不需要。`PyMuPDF` 在脚本首次运行时自动通过 `shared.ensure_deps()` 安装。确保本机有 Python 3.8+ 和 `pip` 即可。

### 如何更新简历或项目代码？

更新 `resume/`、`doc/`、`projects/` 目录下的文件后，重新输入 `/intv`，所有脚本会自动重新执行并生成最新的配置和数据。

### 面试过程中能查看源码吗？

能。面试官（AI）可以通过 `python scripts/searcher.py -q <关键词>` 实时搜索你的项目源码，并基于真实代码提问。

### 支持英文面试吗？

支持。配置中选择"英文面试型"面试官风格，全程将以英文进行面试。

---

<p align="center">
  <sub>Built for developers who take interviews seriously.</sub>
</p>
