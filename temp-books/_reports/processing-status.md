# VizTell 电子书整理状态

- 当前正式目录：`temp-books/`
- 原目录：`temp-book/`（已迁移）
- 执行位置：`main`，直接提交主分支
- 书籍子目录：30
- 根目录独立 Markdown：1
- Markdown 文件：31
- 本次已完成：目录根路径迁移、书籍目录名称去冗余、资源文件相对层级保留。
- 本次未宣称完成：逐本正文格式化、OCR 修复、图片 OCR 与逐图验收。

## 书籍目录名称映射

- `AI AGENT MASTERY with Claude AI A Practical Guide to Building Smart Systems That Plan, Reason, and Execute (Kevlin Henney) (z-library.sk, 1lib.sk, z-lib.sk)` → `AI AGENT MASTERY with Claude AI A Practical Guide to Building Smart Systems That Plan, Reason, a…`
- `AI AGENT SKILLS FOR CLAUDE, CODEX, AND BEYOND The Beginner’s Guide to Building Portable AI Skills for Agents with SKILL.md No… (Volkmann, Erik) (z-library.s` → `AI AGENT SKILLS FOR CLAUDE, CODEX, AND BEYOND The Beginner’s Guide to Building Portable AI Skill…`
- `AI Agents and Applications With LangChain, LangGraph, and MCP (Roberto Infante) (z-library.sk, 1lib.sk, z-lib.sk)` → `AI Agents and Applications With LangChain, LangGraph, and MCP`
- `AI Agents in Action (Micheal Lanham) (z-library.sk, 1lib.sk, z-lib.sk)` → `AI Agents in Action`
- `AI Agent开发与应用基于大模型的智能体构建 [转换版] (凌峰) (z-library.sk, 1lib.sk, z-lib.sk)` → `AI Agent开发与应用基于大模型的智能体构建 [转换版]`
- `AI Strategy 2025 for Marketing Teams - ChatGPT, GPT4, Claude, SEO for LLMs, AI Agents, Prompts, AI Tools (Henrik Roth) (z-library.sk, 1lib.sk, z-lib.sk)` → `AI Strategy 2025 for Marketing Teams - ChatGPT, GPT4, Claude, SEO for LLMs, AI Agents, Prompts,…`
- `Agentic AI Data Architectures How Distributed SQL Unifies Enterprise Scale and AI-Native Application Design (Blaize Stewart, Ed Huang) (z-library.sk, 1lib.sk, z` → `Agentic AI Data Architectures How Distributed SQL Unifies Enterprise Scale and AI-Native Applica…`
- `Agentic AI For Dummies (Pam Baker) (z-library.sk, 1lib.sk, z-lib.sk)` → `Agentic AI For Dummies`
- `Agentic AI for Cybersecurity Building Autonomous Defenders and Adversaries (Omar Santos) (z-library.sk, 1lib.sk, z-lib.sk)` → `Agentic AI for Cybersecurity Building Autonomous Defenders and Adversaries`
- `Agentic Artificial Intelligence Harnessing AI Agents to Reinvent Business, Work, and Life (Pascal Bornet, Jochen Wirtz etc.) (z-library.sk, 1lib.sk, z-lib.sk)` → `Agentic Artificial Intelligence Harnessing AI Agents to Reinvent Business, Work, and Life`
- `Agentic Coding for beginners The Future of Software Development with AI Agents, Copilot, and Context-Aware Coding (Peter Cook) (z-library.sk, 1lib.sk, z-lib.sk)` → `Agentic Coding for beginners The Future of Software Development with AI Agents, Copilot, and Con…`
- `Agentic RAG Systems Design, Build  Deploy Production Ready Knowledge-Powered AI Agents Master GraphRAG, Vector Search,… (Norman, Raymond) (z-library.sk, 1lib` → `Agentic RAG Systems Design, Build Deploy Production Ready Knowledge-Powered AI Agents Master Gra…`
- `Building AI Agent Platforms Tools and Tactics to Scale AI Applications Across the Enterprise (Ben OMahony, Fabian Nonnenmacher) (z-library.sk, 1lib.sk, z-lib.sk` → `Building AI Agent Platforms Tools and Tactics to Scale AI Applications Across the Enterprise`
- `Claude AI Bible The Complete Guide to Mastering Claude, Claude Code, Claude Cowork, MCP, AI Agents, Automation  Advanced… (Stephen Clear) (z-library.sk, 1lib` → `Claude AI Bible The Complete Guide to Mastering Claude, Claude Code, Claude Cowork, MCP, AI Agen…`
- `Enterprise Guide for Implementing Generative AI and Agentic AI A Practical Guide to Developing, Deploying, and… (Shakuntala Gupta Edward, Rahul Bhattacharya e` → `Enterprise Guide for Implementing Generative AI and Agentic AI A Practical Guide to Developing,…`
- `Harness Patterns for Agentic AI with Claude Code and Hermes Agent (Ken Huang and Grace Huang) (z-library.sk, 1lib.sk, z-lib.sk)` → `Harness Patterns for Agentic AI with Claude Code and Hermes Agent`
- `Master Manus AI Build Autonomous Agents and Automate Workflows Step-by-Step The complete guide written by the AI itself —… (Leandro Calado) (z-library.sk, 1` → `Master Manus AI Build Autonomous Agents and Automate Workflows Step-by-Step The complete guide w…`
- `Mastering AI Agents A Comprehensive Guide for Evaluating AI Agents (Pratik Bhavsar) (z-library.sk, 1lib.sk, z-lib.sk)` → `Mastering AI Agents A Comprehensive Guide for Evaluating AI Agents`
- `Mastering AI Agents A Practical Handbook for Understanding, Building, and Leveraging LLM-Powered Autonomous Systems to… (Marcus Lighthaven) (z-library.sk, 1li` → `Mastering AI Agents A Practical Handbook for Understanding, Building, and Leveraging LLM-Powered…`
- `Mastering LangChain and LangGraph Build RAG and Agentic AI Applications with LLMs, MCP, and LangChain Agents (Ankur Kulshreshtha) (z-library.sk, 1lib.sk, z-lib` → `Mastering LangChain and LangGraph Build RAG and Agentic AI Applications with LLMs, MCP, and Lang…`
- `Mastering RAG for AI Agents Build Smarter, Data-Driven AI Systems (Jason Brener) (z-library.sk, 1lib.sk, z-lib.sk)` → `Mastering RAG for AI Agents Build Smarter, Data-Driven AI Systems`
- `Next-Gen Chatbots  RAG From Zero to Hero Architect Chatbots  Autonomous Agents with LangChain using advanced RAG  Vector… (Academy, Temotec AI) (z-library.sk,` → `Next-Gen Chatbots RAG From Zero to Hero Architect Chatbots Autonomous Agents with LangChain usin…`
- `Practical Multi-Agent AI Systems How to Architect, Build, and Scale Next-Generation AI Systems That Work in the Real World (Murali Kashaboina) (z-library.sk, 1l` → `Practical Multi-Agent AI Systems How to Architect, Build, and Scale Next-Generation AI Systems T…`
- `Systems Thinking for Agentic AI A Software Architect’s Guide to Building Reliable LLM and Agent Systems (Ediz Najim) (z-library.sk, 1lib.sk, z-lib.sk)` → `Systems Thinking for Agentic AI A Software Architect’s Guide to Building Reliable LLM and Agent…`
- `Systems Thinking for Agentic AI Design reliable LLM and agentic AI systems with RAG, MCP, guardrails, evaluation, and… (Ediz Najim) (z-library.sk, 1lib.sk, z-` → `Systems Thinking for Agentic AI Design reliable LLM and agentic AI systems with RAG, MCP, guardr…`
- `The Agentic Enterprise A Leaders Guide to Orchestrating, Governing, and Scaling AI Agent Systems (Babak Hodjat) (z-library.sk, 1lib.sk, z-lib.sk)` → `The Agentic Enterprise A Leaders Guide to Orchestrating, Governing, and Scaling AI Agent Systems`
- `The Bible of Agentic AI Systems Building Intelligent Agents with Python (Stefanos Drakos) (z-library.sk, 1lib.sk, z-lib.sk)` → `The Bible of Agentic AI Systems Building Intelligent Agents with Python`
- `The Rise of AI Agents Integrating AI, Blockchain Technologies, and Quantum Computing (Petar Radanliev) (z-library.sk, 1lib.sk, z-lib.sk)` → `The Rise of AI Agents Integrating AI, Blockchain Technologies, and Quantum Computing`
- `Ultimate Multimodal Transformer Models Master LLMs, Vision Transformers, RAG, AI Agents, Fine-Tuning, and Multimodal AI… (Mahesh Anand) (z-library.sk, 1lib.sk` → `Ultimate Multimodal Transformer Models Master LLMs, Vision Transformers, RAG, AI Agents, Fine-Tu…`
- `榨书：主动成长的高回报读书法 (格格)` → `榨书：主动成长的高回报读书法`

## 逐本处理状态

| 书籍目录 | 状态 | 说明 |
|---|---|---|
| AI AGENT MASTERY with Claude AI A Practical Guide to Building Smart Systems That Plan, Reason, a… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| AI AGENT SKILLS FOR CLAUDE, CODEX, AND BEYOND The Beginner’s Guide to Building Portable AI Skill… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| AI Agents and Applications With LangChain, LangGraph, and MCP | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| AI Agents in Action | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| AI Agent开发与应用基于大模型的智能体构建 [转换版] | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| AI Strategy 2025 for Marketing Teams - ChatGPT, GPT4, Claude, SEO for LLMs, AI Agents, Prompts,… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Agentic AI Data Architectures How Distributed SQL Unifies Enterprise Scale and AI-Native Applica… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Agentic AI For Dummies | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Agentic AI for Cybersecurity Building Autonomous Defenders and Adversaries | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Agentic Artificial Intelligence Harnessing AI Agents to Reinvent Business, Work, and Life | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Agentic Coding for beginners The Future of Software Development with AI Agents, Copilot, and Con… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Agentic RAG Systems Design, Build Deploy Production Ready Knowledge-Powered AI Agents Master Gra… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Building AI Agent Platforms Tools and Tactics to Scale AI Applications Across the Enterprise | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Claude AI Bible The Complete Guide to Mastering Claude, Claude Code, Claude Cowork, MCP, AI Agen… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Enterprise Guide for Implementing Generative AI and Agentic AI A Practical Guide to Developing,… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Harness Patterns for Agentic AI with Claude Code and Hermes Agent | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Master Manus AI Build Autonomous Agents and Automate Workflows Step-by-Step The complete guide w… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Mastering AI Agents A Comprehensive Guide for Evaluating AI Agents | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Mastering AI Agents A Practical Handbook for Understanding, Building, and Leveraging LLM-Powered… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Mastering LangChain and LangGraph Build RAG and Agentic AI Applications with LLMs, MCP, and Lang… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Mastering RAG for AI Agents Build Smarter, Data-Driven AI Systems | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Next-Gen Chatbots RAG From Zero to Hero Architect Chatbots Autonomous Agents with LangChain usin… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Practical Multi-Agent AI Systems How to Architect, Build, and Scale Next-Generation AI Systems T… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Systems Thinking for Agentic AI A Software Architect’s Guide to Building Reliable LLM and Agent… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Systems Thinking for Agentic AI Design reliable LLM and agentic AI systems with RAG, MCP, guardr… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| The Agentic Enterprise A Leaders Guide to Orchestrating, Governing, and Scaling AI Agent Systems | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| The Bible of Agentic AI Systems Building Intelligent Agents with Python | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| The Rise of AI Agents Integrating AI, Blockchain Technologies, and Quantum Computing | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| Ultimate Multimodal Transformer Models Master LLMs, Vision Transformers, RAG, AI Agents, Fine-Tu… | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| 榨书：主动成长的高回报读书法 | not_processed | 目录已迁移；正文待按 R3.1 逐本修复 |
| 根目录独立书稿 | not_processed | 文件已迁移；正文待按 R3.1 逐本修复 |

## 执行规则

1. 不总结、不压缩、不改写作者正文。
2. 修复标题层级、标题与正文粘连、错误换行、列表、表格和可确认的 OCR 错误。
3. 图片引用和相对路径必须逐项验证；不能读取的图片保留引用并标记 `needs_review`。
4. 不因文件名或图片尺寸推测图片内容。
5. 每本书独立记录修改数量、图片引用数量、正文完整性检查和验收状态。
6. 只有内容级验收通过才标记 `passed`。
