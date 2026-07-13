# Interview Skill 设计文档

## 概述

一个 Claude Code Skill，结合 Python 后端脚本，提供定制化的程序员技术面试模拟。
用户输入 `/intv` 触发面试流程。

## 架构

```
interview-skill/
├── skill/
│   └── interview.md              # Claude Code Skill 定义文件
├── scripts/
│   ├── config.py                 # 面试配置 TUI（rich 库）
│   ├── indexer.py                # 项目文件索引生成
│   ├── resume_parser.py          # PDF 简历解析
│   ├── doc_scanner.py            # doc/ 知识库扫描
│   └── searcher.py               # 面试中实时代码搜索
├── data/                          # 生成的 JSON 数据（.gitignore）
│   ├── config.json               # 用户面试配置快照
│   ├── project_index.json        # 项目文件索引表
│   ├── resume.json               # 简历结构化提取
│   └── knowledge_base.json       # 知识库内容索引
├── resume/                        # 用户放置简历 PDF
├── doc/                           # 用户放置面试知识库（md/txt/pdf）
├── projects/                      # 用户的项目代码（可配置路径）
└── requirements.txt               # Python 依赖
```

## 核心流程

```
用户输入 "/intv"
  → Python config.py 弹出 TUI 菜单让用户选择面试配置 → 输出 data/config.json
  → Python indexer.py 扫描 projects/ → 输出 data/project_index.json
  → Python resume_parser.py 解析 resume/*.pdf → 输出 data/resume.json
  → Python doc_scanner.py 扫描 doc/ → 输出 data/knowledge_base.json
  → Claude Code 读取所有 data/*.json
  → Claude Code 以面试官身份开始面试对话
  → 面试中 Claude 调用 searcher.py 实时搜索项目代码
  → 面试结束，Claude 给出评分 + 反馈
```

## 面试配置参数

用户通过 `config.py` (rich TUI) 依次选择：

### 1. 面试门类
- 通用基础（数据结构与算法、OS、网络、数据库）
- Java 后端
- Python 后端
- 前端（HTML/CSS/JS/TS）
- Vue/React 前端框架
- 全栈
- 移动端
- 数据工程
- AI/ML
- Agent 开发
- 大模型开发
- DevOps/SRE

### 2. 目标公司类型
- 中国大厂（字节/腾讯/阿里/美团等）
- 外企大厂（Google/Meta/Amazon/Microsoft 等）
- 中小创业公司
- 国企/银行
- 不考虑公司，通用面试

### 3. 工作类型
- 日常实习
- 暑期实习
- 应届校招
- 社招 1-3 年
- 社招 3-5 年
- 社招 5+ 年

### 4. 薪资范围（可选）
- 10-20K / 20-30K / 30-50K / 50K+

### 5. 面试轮次
- 一面（基础技术面）
- 二面（深度技术面）
- 三面（架构/设计面）
- HR 面

### 6. 面试时长
- 15 分钟（快速摸底）
- 30 分钟（标准）
- 45 分钟（深度）
- 60 分钟（完整模拟）

### 7. 面试官风格
- 严厉拷打型 — 追问到底，指出漏洞
- 温和鼓励型 — 给予肯定，循序渐进
- 专业高效型 — 直奔主题，简洁利落
- 深挖学术型 — 追根究底，深入原理
- 工程实践型 — 关注落地经验、坑和解决方案
- 综合平衡型 — 基础知识 + 项目深挖兼顾
- 压力面试型 — 故意打断、追问、制造时间压力
- 闲聊摸底型 — 先聊项目背景再深入技术
- 英文面试型 — 全程英文提问

## 各组件设计

### 1. Skill 文件 (`skill/interview.md`)

标准 Claude Code Skill 格式，包含：
- Skill 元数据（name: interview, description 等）
- 面试系统 prompt：定义面试官角色、行为准则
- 流程引导：读取 data/*.json → 自我介绍 → 逐轮面试 → 评分
- 配置文件参考：根据 config.json 调整面试风格和内容
- 评分维度：技术深度、表达能力、分析思维、项目经验、代码能力

### 2. indexer.py — 项目文件索引

输入：projects/ 目录（支持多项目）
输出：data/project_index.json

```
{
  "projects": {
    "my-app": {
      "language": "java",
      "framework": "spring-boot",
      "structure": {
        "src/main/java/com/example/": ["Controller.java", "Service.java", ...]
      },
      "classes": [
        {"name": "UserController", "file": "...", "type": "controller", "methods": [...]},
        {"name": "UserService", "file": "...", "type": "service", "methods": [...]}
      ],
      "dependencies": {...}
    }
  },
  "summary": "项目概况摘要，含技术栈、模块列表、行数统计"
}
```

支持语言：Java、HTML、CSS、JS、TS、Vue、React（通过解析 import/component 结构）

### 3. resume_parser.py — 简历解析

输入：resume/*.pdf
输出：data/resume.json

```
{
  "name": "张三",
  "education": [...],
  "work_experience": [...],
  "projects": [{
    "name": "电商平台",
    "role": "后端开发",
    "tech_stack": ["Java", "Spring Boot", "MySQL"],
    "description": "...",
    "star_questions": [   // 自动生成的 STAR 面试题
      {"situation": "...", "task": "...", "action_prompt": "...", "result_prompt": "..."}
    ]
  }],
  "skills": ["Java", "Spring", "MySQL", ...],
  "summary": "..."
}
```

PDF 解析使用 PyMuPDF (fitz) 或 pdfplumber。

### 4. doc_scanner.py — 知识库扫描

输入：doc/*.md, doc/*.txt, doc/*.pdf
输出：data/knowledge_base.json

```
{
  "documents": [
    {"file": "java-concurrency.md", "type": "markdown", "sections": [...], "keywords": [...]},
    ...
  ],
  "topics": {
    "java-concurrency": ["java-concurrency.md", "thread-pool.md"],
    ...
  }
}
```

面试中 Claude 可以根据当前问题主题，从知识库中找到相关内容辅助提问。

### 5. searcher.py — 实时搜索

面试中 Claude 调用：
`python scripts/searcher.py --query "ThreadPoolExecutor" --project my-app`

返回：
```
{
  "matches": [
    {"file": "src/main/java/.../ThreadPoolConfig.java", "lines": "12-30", "content": "..."},
    ...
  ]
}
```

支持关键词搜索和正则搜索。

### 6. config.py — TUI 配置菜单

使用 `rich` 库构建交互式终端菜单，依次让用户选择 7 项配置，支持键盘导航，选择完毕后显示摘要并确认。

## 评分体系

面试结束后，Claude 从以下维度评分（1-10）：

| 维度 | 权重 | 说明 |
|------|------|------|
| 技术基础 | 25% | 语言特性、数据结构、算法、OS、网络 |
| 框架理解 | 20% | 使用的框架的原理和最佳实践 |
| 项目深度 | 25% | 项目经验、架构理解、问题解决 |
| 沟通表达 | 15% | 逻辑清晰度、结构化表达 |
| 代码能力 | 15% | 边界条件、代码风格、效率 |

总分 + 各维度分 + 建设性反馈 + 改进建议。

## 技术依赖

```
rich>=13.0.0          # TUI 菜单
PyMuPDF>=1.23.0       # PDF 解析
pdfplumber>=0.10.0    # PDF 解析备选
```
