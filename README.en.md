# Interview Skill

**Technical Interview Simulator · AI-Powered, Fully Customizable Interview Practice Platform**

<p align="center">
  <a href="README.md">中文</a>
  &nbsp;|&nbsp;
  <a href="README.ja.md">日本語</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue" alt="Python"> <img src="https://img.shields.io/badge/Claude%20Code-Skill-purple" alt="Claude Code Skill"> <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
</p>

---

## Overview

Interview Skill is a **Claude Code**-based technical interview simulator. It integrates your **resume, project code, and knowledge base**, with AI acting as a professional interviewer to deliver a highly realistic and fully customized mock interview experience.

Unlike generic Q&A tools, Interview Skill can:

- **Ask questions based on your resume** — parse your PDF resume, dig into your projects using the STAR framework
- **Ask questions based on your code** — index your source code so the interviewer can reference real code and ask "why did you implement it this way?"
- **Ask questions from your study materials** — incorporate your notes into the questioning to test true understanding
- **Adopt 9 distinct personalities** — from high-pressure interrogation to gentle guidance, simulating different company cultures

---

## Key Features

| Feature | Description |
|---------|-------------|
| **7-Dimension Configuration** | Category(12) · Company Type · Job Level · Salary Range · Round · Duration · Interviewer Style(9) |
| **Resume-Driven** | Auto-parses PDF resumes, extracts tech stack and project experience, generates STAR-framework follow-up questions |
| **Project Code Indexing** | Auto-scans Java/JS/TS/Vue/React projects, generates structured index for code-level questioning |
| **Knowledge Base Integration** | Scans doc/ (md/txt/pdf), indexes by tech keywords, prioritizes topics you've studied |
| **Real-Time Code Search** | Search source code mid-interview for precise implementation-level follow-ups |
| **Adaptive Difficulty** | Adjusts question difficulty based on your responses, mirroring real interview dynamics |
| **5-Axis Scoring** | Post-interview structured scoring with targeted learning recommendations |

---

## One-Click Delivery

**Copy the block below and send it to Claude.** Claude will automatically clone the GitHub repo and set up the complete interview environment:

<pre><code>Please help me with the following:

1. Clone the GitHub repository to the current directory:
   ```
   git clone https://github.com/FishDuM/interview-skill.git .
   ```

2. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Read the project README and then tell me:
   - The project is ready
   - Place resume PDF in resume/
   - Place study notes in doc/
   - Place project code in projects/
   - Run /intv in Claude Code to start
</code></pre>
   - AI interviewer uses the generated JSON config files to conduct the interview
   - See skill/interview.md for full details

3. After creation, tell the user:
   - Place resume PDF in resume/
   - Place study notes in doc/
   - Place project code in projects/
   - Run `/intv` in Claude Code to start
</code></pre>

---

## Manual Setup

### Prerequisites

- Python 3.8+
- Claude Code (recommended) or other Claude client

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/interview-skill.git
cd interview-skill

# 2. Prepare materials
#    Place your resume PDF in resume/
#    Place study notes in doc/
#    Place project code in projects/

# 3. Trigger in Claude Code
/intv
```

> **No manual dependency installation required.** All dependencies (PyMuPDF) auto-install on first run.

---

## Usage Flow

### First-Time Use

1. Type `/intv` in Claude Code
2. Follow the interactive wizard through 7 configuration steps
3. Claude auto-runs scripts to parse resume, index projects, and scan knowledge base
4. Interview begins

### Interview Phases

```
Opening ──▶ Self-Introduction ──▶ Technical Q&A ──▶ Project Deep-Dive ──▶ System Design ──▶ Reverse Q&A ──▶ Feedback
                                      (60-70%)          (20-30%)            ║
                                                                             ╚═ Round 3 or ≥45min only
```

### Subsequent Sessions

- Update materials in `resume/`, `doc/`, or `projects/` and re-run `/intv` to refresh
- Run `/intv` again to re-enter the configuration wizard

---

## Configuration

### Categories

| Category | Focus Areas |
|----------|-------------|
| **General CS** | Data Structures & Algorithms, OS, Networks, Databases |
| **Java Backend** | Java Collections/JVM/Concurrency, Spring Boot, MyBatis, Microservices |
| **Python Backend** | Python internals, Django/Flask/FastAPI, Async Programming |
| **Frontend** | HTML/CSS/JS, DOM/BOM, Browser Internals, Performance |
| **Vue/React** | Reactivity, Virtual DOM, Component Communication, State Management |
| **Full-Stack** | End-to-end understanding |
| **Mobile** | iOS/Android fundamentals, Cross-platform frameworks |
| **Data Engineering** | Hadoop/Spark/Flink, Data Warehousing, ETL |
| **AI/ML** | Classical ML, Deep Learning |
| **Agent Development** | Agent Architecture, Tool Calling, Multi-Agent Systems |
| **LLM Development** | Transformers, Fine-tuning/RLHF, RAG, Prompt Engineering |
| **DevOps/SRE** | CI/CD, Containerization, Monitoring, IaC |

### Interviewer Styles

| Style | Behavior |
|-------|----------|
| **Tough Interrogator** | Chains 3-5 levels deep, calls out gaps directly, no hints |
| **Gentle Encourager** | Affirms first, guides gradually |
| **Professional Efficient** | Straight to the point, concise, no small talk |
| **Academic Deep-Dive** | Questions design motivations, focuses on underlying principles |
| **Engineering Practical** | Real-world experience, production pitfalls, solutions |
| **Balanced** | Equal coverage of fundamentals and project depth |
| **Pressure Test** | Deliberate interruptions, creates time pressure |
| **Casual Chat** | Starts with project background, transitions naturally |
| **English-Only** | Full interview in English |

### Rounds

| Round | Focus |
|-------|-------|
| Round 1 | Breadth and accuracy of fundamentals |
| Round 2 | Project depth, framework internals, performance optimization |
| Round 3 | System design, architecture |
| HR Round | Career planning, teamwork, compensation expectations |

---

## Scoring System

Post-interview scoring across 5 dimensions (1-10 scale):

| Dimension | Weight | Assessment Criteria |
|-----------|--------|--------------------|
| Technical Foundations | 25% | Concept accuracy, knowledge breadth & depth |
| Framework Understanding | 20% | Framework principles, best practices, source code insight |
| Project Depth | 25% | Project complexity, architecture skills, problem-solving |
| Communication | 15% | Logical clarity, structured expression |
| Coding Ability | 15% | Edge case handling, code style, efficiency awareness |

Output: per-dimension scores + weighted total + overall assessment + 3 strengths + 3 improvements + study recommendations + pass probability estimate

---

## Directory Structure

```
interview-skill/
├── skill/
│   └── interview.md              # Skill definition — core AI interviewer prompt
├── scripts/
│   ├── config.py                 # Interview config wizard (zero external deps)
│   ├── indexer.py                # Project file index generator
│   ├── resume_parser.py          # PDF resume parser + STAR question generator
│   ├── doc_scanner.py            # Knowledge base scanner
│   ├── searcher.py               # Real-time code search (called mid-interview)
│   └── shared.py                 # Shared utilities (path constants, JSON I/O, auto-install)
├── data/                         # Generated JSON data (auto, no manual intervention)
├── resume/                       # Place your resume PDF here
├── doc/                          # Place your study notes here (md/txt/pdf)
├── projects/                     # Place your project code here
└── requirements.txt              # Python dependencies
```

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Config UI | Python 3 (stdlib, zero external deps) |
| PDF Parsing | PyMuPDF (auto-installed) |
| Conversation Engine | Claude Code Skill |
| Data Exchange | JSON |

---

## FAQ

### Do I need to install Python dependencies manually?

No. `PyMuPDF` is auto-installed via `shared.ensure_deps()` on first script execution. Just ensure Python 3.8+ and `pip` are available.

### How do I update my resume or project code?

Update the files in `resume/`, `doc/`, or `projects/`, then re-run `/intv` — all scripts will automatically re-execute with the latest data.

### Can the interviewer look at my source code?

Yes. The AI interviewer can run `python scripts/searcher.py -q <keyword>` in real-time to search your project code and ask implementation-specific questions.

### Is English interview supported?

Yes. Select the "English-Only" interviewer style in the configuration wizard.

---

<p align="center">
  <sub>Built for developers who take interviews seriously.</sub>
</p>
