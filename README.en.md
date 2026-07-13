<p align="center">
  <a href="README.md">中文</a>
  &nbsp;|&nbsp;
  <a href="README.ja.md">日本語</a>
</p>

---

# 🎯 Interview Skill — Technical Interview Simulator for Programmers

## Overview

Interview Skill is a **Claude Code**-based interview simulator. It integrates your resume, project code, and knowledge base, with AI acting as a professional interviewer to deliver a highly customized technical interview experience.

## Features

- **🎛️ 7-Dimensional Configuration**: Category (12 options), Company Type (5), Job Level (6), Salary Range, Interview Round, Duration, Interviewer Style (9)
- **📄 Resume-Driven**: Auto-parses PDF resumes, extracts tech stack and project experience, generates STAR-framework questions
- **📂 Project Indexing**: Auto-scans Java/JS/TS/Vue/React projects, generates structured file indexes for code-based questioning
- **📚 Knowledge Base**: Scans doc/ directory (md/txt/pdf), indexes by tech keywords for targeted questioning
- **🔍 Real-Time Search**: Search project source code during the interview for deep-dive follow-ups
- **📊 5-Axis Scoring**: Technical Foundations (25%), Framework Understanding (20%), Project Depth (25%), Communication (15%), Coding Ability (15%)
- **👔 9 Interviewer Styles**: Tough Interrogator / Gentle Encourager / Professional Efficient / Academic Deep-Dive / Engineering Practical / Balanced / Pressure Test / Casual Chat / English-Only

## Quick Start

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

## Directory Structure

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

## Configuration Options

| Option | Values |
|--------|--------|
| **Category** | General CS / Java Backend / Python Backend / Frontend / Vue-React / Full-Stack / Mobile / Data Engineering / AI-ML / Agent Development / LLM Development / DevOps-SRE |
| **Company Type** | Chinese Big Tech / FAANG-like / Startup / State-Owned / General |
| **Job Level** | Daily Intern / Summer Intern / New Grad / 1-3 Yrs / 3-5 Yrs / 5+ Yrs |
| **Salary Range** | 10-20K / 20-30K / 30-50K / 50K+ / Not Set |
| **Round** | Round 1 (Fundamentals) / Round 2 (Deep-Dive) / Round 3 (Architecture) / HR Round |
| **Duration** | 15 min / 30 min / 45 min / 60 min |
| **Style** | Tough Interrogator / Gentle Encourager / Professional Efficient / Academic Deep-Dive / Engineering Practical / Balanced / Pressure Test / Casual Chat / English-Only |

## Interview Phases

1. **Opening** — Interviewer self-introduction based on chosen style
2. **Self-Introduction** — Your 2-3 minute introduction
3. **Technical Q&A** — Questions from fundamentals to advanced (60-70%)
4. **Project Deep-Dive** — Questions on your resume projects and code (20-30%)
5. **System Design** — For round 3 or sessions ≥ 45 minutes
6. **Reverse Q&A** — Your turn to ask questions
7. **Scoring & Feedback** — 5-axis scores + overall assessment + strengths/improvements + study recommendations

## Tech Stack

- Python 3 + Rich (TUI menus)
- PyMuPDF (PDF resume parsing)
- Claude Code Skill (interview conversation engine)
