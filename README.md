# 🎯 Interview Skill — 程序员技术面试模拟器

[![中文](https://img.shields.io/badge/lang-中文-red.svg)](#中文)
[![English](https://img.shields.io/badge/lang-English-blue.svg)](#english)
[![日本語](https://img.shields.io/badge/lang-日本語-green.svg)](#日本語)

---

<a name="中文"></a>
## 中文

### 简介

Interview Skill 是一个基于 **Claude Code** 的面试模拟工具。它将你的简历、项目代码和知识库整合在一起，由 AI 扮演专业面试官，提供高度定制化的技术面试模拟体验。

### 功能特性

- **🎛️ 7 维面试配置**：门类（12 种）、公司类型（5 种）、工作类型（6 种）、薪资范围、面试轮次、时长、面试官风格（9 种）
- **📄 简历驱动面试**：自动解析 PDF 简历，提取技术栈和项目经历，生成 STAR 框架提问
- **📂 项目代码索引**：自动扫描 Java / JS / TS / Vue / React 项目，生成结构化文件索引，面试官可基于真实代码提问
- **📚 知识库联动**：扫描 doc/ 目录下的 md / txt / pdf 文件，按技术关键词索引，面试官优先从你准备的知识点出题
- **🔍 实时代码搜索**：面试中实时搜索项目源码，精准追问实现细节
- **📊 五维评分体系**：技术基础（25%）、框架理解（20%）、项目深度（25%）、沟通表达（15%）、代码能力（15%）
- **👔 9 种面试官风格**：严厉拷打 / 温和鼓励 / 专业高效 / 深挖学术 / 工程实践 / 综合平衡 / 压力面试 / 闲聊摸底 / 英文面试

### 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 准备材料
#    - 将简历 PDF 放入 resume/ 目录
#    - 将面试知识库（md/txt/pdf）放入 doc/ 目录
#    - 将项目代码放入 projects/ 目录

# 3. 在 Claude Code 中输入
/intv
```

### 目录结构

```
interview-skill/
├── skill/
│   └── interview.md              # Claude Code Skill 定义文件
├── scripts/
│   ├── config.py                 # 面试配置 TUI（Rich 库）
│   ├── indexer.py                # 项目文件索引生成器
│   ├── resume_parser.py          # PDF 简历解析 + STAR 问题生成
│   ├── doc_scanner.py            # 知识库扫描器
│   ├── searcher.py               # 实时代码搜索工具
│   └── shared.py                 # 共享工具模块
├── data/                         # 生成的 JSON 数据（自动）
├── resume/                       # 放置你的简历 PDF
├── doc/                          # 放置面试知识库
├── projects/                     # 放置你的项目代码
└── requirements.txt              # Python 依赖
```

### 面试配置详解

| 配置项 | 可选值 |
|--------|--------|
| **面试门类** | 通用基础 / Java后端 / Python后端 / 前端 / Vue/React / 全栈 / 移动端 / 数据工程 / AI/ML / Agent开发 / 大模型开发 / DevOps/SRE |
| **目标公司** | 中国大厂 / 外企大厂 / 中小创业公司 / 国企银行 / 通用 |
| **工作类型** | 日常实习 / 暑期实习 / 应届校招 / 社招1-3年 / 社招3-5年 / 社招5年+ |
| **薪资范围** | 10-20K / 20-30K / 30-50K / 50K+ / 不设薪资 |
| **面试轮次** | 一面（基础） / 二面（深度） / 三面（架构） / HR面 |
| **面试时长** | 15分钟 / 30分钟 / 45分钟 / 60分钟 |
| **面试官风格** | 严厉拷打 / 温和鼓励 / 专业高效 / 深挖学术 / 工程实践 / 综合平衡 / 压力面试 / 闲聊摸底 / 英文面试 |

### 面试流程

1. **开场白** — 面试官根据风格自我介绍，说明流程
2. **自我介绍** — 你进行 2-3 分钟自我介绍
3. **技术问答** — 根据门类从基础到深入出题（60-70% 时间）
4. **项目深挖** — 针对简历和项目代码提问（20-30% 时间）
5. **系统设计** — 三面或长面试专属环节
6. **反问环节** — 你来提问
7. **评分反馈** — 五维评分 + 综合评价 + 优点/改进点 + 学习建议

### 技术栈

- Python 3 + Rich（TUI 菜单）
- PyMuPDF（PDF 简历解析）
- Claude Code Skill（面试对话引擎）

---

<a name="english"></a>
## English

### Overview

Interview Skill is a **Claude Code**-based interview simulator. It integrates your resume, project code, and knowledge base, with AI acting as a professional interviewer to deliver a highly customized technical interview experience.

### Features

- **🎛️ 7-Dimensional Configuration**: Category (12 options), Company Type (5), Job Level (6), Salary Range, Interview Round, Duration, Interviewer Style (9)
- **📄 Resume-Driven**: Auto-parses PDF resumes, extracts tech stack and project experience, generates STAR-framework questions
- **📂 Project Indexing**: Auto-scans Java/JS/TS/Vue/React projects, generates structured file indexes for code-based questioning
- **📚 Knowledge Base**: Scans doc/ directory (md/txt/pdf), indexes by tech keywords for targeted questioning
- **🔍 Real-Time Search**: Search project source code during the interview for deep-dive follow-ups
- **📊 5-Axis Scoring**: Technical Foundations (25%), Framework Understanding (20%), Project Depth (25%), Communication (15%), Coding Ability (15%)
- **👔 9 Interviewer Styles**: Tough Interrogator / Gentle Encourager / Professional Efficient / Academic Deep-Dive / Engineering Practical / Balanced / Pressure Test / Casual Chat / English-Only

### Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Prepare materials
#    - Place your resume PDF in resume/
#    - Place interview prep notes (md/txt/pdf) in doc/
#    - Place your project code in projects/

# 3. Trigger in Claude Code
/intv
```

### Directory Structure

```
interview-skill/
├── skill/
│   └── interview.md              # Claude Code Skill definition
├── scripts/
│   ├── config.py                 # Interview config TUI (Rich)
│   ├── indexer.py                # Project file indexer
│   ├── resume_parser.py          # PDF resume parser + STAR questions
│   ├── doc_scanner.py            # Knowledge base scanner
│   ├── searcher.py               # Real-time code search
│   └── shared.py                 # Shared utilities
├── data/                         # Generated JSON (auto)
├── resume/                       # Place your resume PDF here
├── doc/                          # Place your interview prep notes here
├── projects/                     # Place your project code here
└── requirements.txt              # Python dependencies
```

### Interview Phases

1. **Opening** — Interviewer self-introduction based on chosen style
2. **Self-Introduction** — Your 2-3 minute introduction
3. **Technical Q&A** — Questions from fundamentals to advanced (60-70%)
4. **Project Deep-Dive** — Questions on your resume projects and code (20-30%)
5. **System Design** — For round 3 or sessions ≥ 45 minutes
6. **Reverse Q&A** — Your turn to ask questions
7. **Scoring & Feedback** — 5-axis scores + overall assessment + strengths/improvements + study recommendations

### Tech Stack

- Python 3 + Rich (TUI menus)
- PyMuPDF (PDF resume parsing)
- Claude Code Skill (interview conversation engine)

---

<a name="日本語"></a>
## 日本語

### 概要

Interview Skill は **Claude Code** ベースの面接シミュレーターです。履歴書、プロジェクトコード、ナレッジベースを統合し、AI がプロの面接官として高度にカスタマイズされた技術面接体験を提供します。

### 機能

- **🎛️ 7次元の面接設定**：分野（12種）、企業タイプ（5種）、職務レベル（6種）、給与範囲、面接ラウンド、時間、面接官スタイル（9種）
- **📄 履歴書駆動**: PDF履歴書を自動解析し、技術スタックとプロジェクト経験を抽出、STARフレームワークの質問を生成
- **📂 プロジェクトインデックス**: Java/JS/TS/Vue/React プロジェクトを自動スキャンし、構造化インデックスを生成
- **📚 ナレッジベース連携**: doc/ ディレクトリ内の md/txt/pdf をスキャンし、技術キーワードでインデックス化
- **🔍 リアルタイム検索**: 面接中にプロジェクトのソースコードを検索し、詳細な質問を実現
- **📊 5軸評価**: 技術基礎（25%）、フレームワーク理解（20%）、プロジェクト深度（25%）、コミュニケーション（15%）、コーディング能力（15%）
- **👔 9種の面接官**: 厳格追求型 / 優しい励まし型 / プロ効率型 / 学術深掘り型 / エンジニアリング実践型 / バランス型 / プレッシャー型 / カジュアル摸底型 / 英語面接型

### クイックスタート

```bash
# 1. 依存関係のインストール
pip install -r requirements.txt

# 2. 資料の準備
#    - 履歴書 PDF を resume/ に配置
#    - 面接対策資料（md/txt/pdf）を doc/ に配置
#    - プロジェクトコードを projects/ に配置

# 3. Claude Code で起動
/intv
```

### ディレクトリ構成

```
interview-skill/
├── skill/
│   └── interview.md              # Claude Code Skill 定義ファイル
├── scripts/
│   ├── config.py                 # 面接設定 TUI（Rich）
│   ├── indexer.py                # プロジェクトファイルインデクサー
│   ├── resume_parser.py          # PDF履歴書パーサー + STAR質問生成
│   ├── doc_scanner.py            # ナレッジベーススキャナー
│   ├── searcher.py               # リアルタイムコード検索
│   └── shared.py                 # 共有ユーティリティ
├── data/                         # 生成される JSON（自動）
├── resume/                       # 履歴書 PDF をここに配置
├── doc/                          # 面接対策資料をここに配置
├── projects/                     # プロジェクトコードをここに配置
└── requirements.txt              # Python 依存関係
```

### 面接の流れ

1. **オープニング** — 選択したスタイルで面接官が自己紹介
2. **自己紹介** — あなたの番（2〜3分）
3. **技術質疑** — 基礎から応用まで（60〜70%）
4. **プロジェクト深掘り** — 履歴書のプロジェクトとコードについて質問（20〜30%）
5. **システム設計** — 3次面接または45分以上の場合
6. **逆質問** — あなたが質問する番
7. **評価とフィードバック** — 5軸スコア + 総合評価 + 長所/改善点 + 学習アドバイス

### 技術スタック

- Python 3 + Rich（TUIメニュー）
- PyMuPDF（PDF履歴書解析）
- Claude Code Skill（面接対話エンジン）

---

<p align="center">
  <sub>Built with ❤️ by Claude Opus 4.8</sub>
</p>
