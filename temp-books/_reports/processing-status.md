# VizTell 电子书整理状态

## 目录迁移

- 主分支：`main`（直接提交，没有新建执行分支）
- 原目录：`temp-book/`
- 新目录：`temp-books/`
- 书籍子目录：30
- Markdown 书稿：31（目录内书稿与根级书稿均计入）
- 图片与资源：随书目录整体迁移，保留原文件 Blob 与相对层级
- 目录命名：已去除下载站来源、作者尾缀和过长冗余描述，采用较短书名识别名

## 目录名称映射

- `AI AGENT MASTERY with Claude AI A Practical Guide to Building Smart Systems That Plan, Reason, a…` → `AI Agent Mastery`
- `AI AGENT SKILLS FOR CLAUDE, CODEX, AND BEYOND The Beginner’s Guide to Building Portable AI Skill…` → `AI Agent Skills for Claude Codex and Beyond`
- `AI Agents and Applications With LangChain, LangGraph, and MCP` → `AI Agents and Applications`
- `AI Agents in Action` → `AI Agents in Action`
- `AI Agent开发与应用基于大模型的智能体构建 [转换版]` → `AI Agent开发与应用`
- `AI Strategy 2025 for Marketing Teams - ChatGPT, GPT4, Claude, SEO for LLMs, AI Agents, Prompts,…` → `AI Strategy 2025`
- `Agentic AI Data Architectures How Distributed SQL Unifies Enterprise Scale and AI-Native Applica…` → `Agentic AI Data Architectures`
- `Agentic AI For Dummies` → `Agentic AI For Dummies`
- `Agentic AI for Cybersecurity Building Autonomous Defenders and Adversaries` → `Agentic AI for Cybersecurity`
- `Agentic Artificial Intelligence Harnessing AI Agents to Reinvent Business, Work, and Life` → `Agentic Artificial Intelligence`
- `Agentic Coding for beginners The Future of Software Development with AI Agents, Copilot, and Con…` → `Agentic Coding for Beginners`
- `Agentic RAG Systems Design, Build Deploy Production Ready Knowledge-Powered AI Agents Master Gra…` → `Agentic RAG Systems`
- `Building AI Agent Platforms Tools and Tactics to Scale AI Applications Across the Enterprise` → `Building AI Agent Platforms`
- `Claude AI Bible The Complete Guide to Mastering Claude, Claude Code, Claude Cowork, MCP, AI Agen…` → `Claude AI Bible`
- `Enterprise Guide for Implementing Generative AI and Agentic AI A Practical Guide to Developing,…` → `Enterprise Guide for Generative AI`
- `Harness Patterns for Agentic AI with Claude Code and Hermes Agent` → `Harness Patterns for Agentic AI`
- `Master Manus AI Build Autonomous Agents and Automate Workflows Step-by-Step The complete guide w…` → `Master Manus AI`
- `Mastering AI Agents A Comprehensive Guide for Evaluating AI Agents` → `Mastering AI Agents - Evaluation Guide`
- `Mastering AI Agents A Practical Handbook for Understanding, Building, and Leveraging LLM-Powered…` → `Mastering AI Agents - Practical Handbook`
- `Mastering LangChain and LangGraph Build RAG and Agentic AI Applications with LLMs, MCP, and Lang…` → `Mastering LangChain and LangGraph`
- `Mastering RAG for AI Agents Build Smarter, Data-Driven AI Systems` → `Mastering RAG for AI Agents`
- `Next-Gen Chatbots RAG From Zero to Hero Architect Chatbots Autonomous Agents with LangChain usin…` → `Next-Gen Chatbots and RAG`
- `Practical Multi-Agent AI Systems How to Architect, Build, and Scale Next-Generation AI Systems T…` → `Practical Multi-Agent AI Systems`
- `Systems Thinking for Agentic AI A Software Architect’s Guide to Building Reliable LLM and Agent…` → `Systems Thinking for Agentic AI - Architect Guide`
- `Systems Thinking for Agentic AI Design reliable LLM and agentic AI systems with RAG, MCP, guardr…` → `Systems Thinking for Agentic AI - RAG and MCP`
- `The Agentic Enterprise A Leaders Guide to Orchestrating, Governing, and Scaling AI Agent Systems` → `The Agentic Enterprise`
- `The Bible of Agentic AI Systems Building Intelligent Agents with Python` → `The Bible of Agentic AI Systems`
- `The Rise of AI Agents Integrating AI, Blockchain Technologies, and Quantum Computing` → `The Rise of AI Agents`
- `Ultimate Multimodal Transformer Models Master LLMs, Vision Transformers, RAG, AI Agents, Fine-Tu…` → `Ultimate Multimodal Transformer Models`
- `榨书：主动成长的高回报读书法` → `榨书`

## 本轮内容级初检与第一轮修复

本轮对 31 份 Markdown 逐一进行代码围栏感知的标题扫描，并完成第一轮书名与标题层级规范化。

### 修复结果

- Markdown 书稿：31 份。
- 修复前真实 H1 总数：1408。
- 修复前 H1 数量不等于 1 的书稿：25 份；原本恰好 1 个 H1 的书稿：6 份。
- 修复后：31/31 份书稿均恰好有 1 个 H1，且 H1 为书名。
- 新增书名 H1：21 份；保留并规范原有书名 H1：10 份。
- 调整标题行：12,969 行；标题层级调整约 13,027 次。
- 为保持层级关系，20 个原本已到 H6 的标题无法再下移，分别集中在《Agentic AI for Cybersecurity》和《Building AI Agent Platforms》，需人工复核。
- 图片引用：2768 条；每份书稿修改前后图片引用字符串及数量均保持不变。
- `<!-- page:N -->` 页面标记：0。
- 超过 2500 字符的长行：仍有 6 行，集中在 3 份书稿。
- 仍只有一个标题、缺少章节结构的书稿：3 份——《Agentic Artificial Intelligence》《Master Manus AI》《Next-Gen Chatbots and RAG》。

### 图片资源复核

- 递归 Git Tree 中旧路径 `temp-book/`：0 个条目。
- GitHub 仓库代码搜索 `temp-book/` 与 `temp-book`：均未返回匹配项；这是索引搜索结果，不替代对所有历史文档文本的穷举扫描。
- 2768 条图片引用中，2765 条能映射到迁移后的仓库资源。
- 根级《构建Agentic AI系统》书稿有 3 条占位引用（`image` 两处、`chart` 一处）没有对应资源。原引用保留，状态为 `needs_review`，没有伪造或擅自删除图片。
- 《Mastering LangChain and LangGraph》中出现的 `![alt](src)` 位于正文示例文字中，不是真实图片引用，不计为断链。

### 重要边界

本轮完成的是**书名 H1 与整体标题层级第一轮修复**：对已有正确书名 H1 的书稿保留该标题，并把后续层级整体下移一级；对书名 H1 缺失或错误的书稿插入正式书名 H1，并保留原有标题内容、整体下移一级。代码围栏内的内容不参与标题调整。

这不是完整的 R3.1 格式化。尚未完成的工作包括：

- 按每本书自身目录语义复核章、节、小节的具体层级，尤其是 H6 封顶的 20 个标题；
- 标题与正文粘连、错误换行、段落重排；
- 列表、嵌套列表、表格渲染检查；
- OCR 错字、重复文本、页眉页脚、广告片段清理；
- 对纯文字图片执行 OCR 转写，并对图片、表格、图表逐项验收；
- 逐本检查内容完整性、标题覆盖率和 Markdown 渲染。

## 逐本状态

| 书稿 | 当前 H1 | 状态 | 后续重点 |
|---|---:|---|---|
| AI Agent Mastery | 1 | needs_review | 长行与章节层级语义复核 |
| AI Agent Skills for Claude Codex and Beyond | 1 | needs_review | 深层标题与前置内容结构复核 |
| AI Agents and Applications | 1 | needs_review | 3 条超长行、章节层级与图片复核 |
| AI Agents in Action | 1 | needs_review | 2 条超长行、章节与小节编号复核 |
| AI Agent开发与应用 | 1 | needs_review | 章节编号、正文粘连与图片复核 |
| AI Strategy 2025 | 1 | needs_review | 标题损坏、列表及正文结构复核 |
| Agentic AI Data Architectures | 1 | needs_review | 目录、章节结构和图像引用复核 |
| Agentic AI For Dummies | 1 | needs_review | 目录与深层标题语义复核 |
| Agentic AI for Cybersecurity | 1 | needs_review | 5 个 H6 封顶标题需复核 |
| Agentic Artificial Intelligence | 1 | needs_review | 仅有 1 个标题，需恢复正文结构 |
| Agentic Coding for Beginners | 1 | needs_review | 章节与小节结构复核 |
| Agentic RAG Systems | 1 | needs_review | 1 条超长行及标题结构复核 |
| Building AI Agent Platforms | 1 | needs_review | 15 个 H6 封顶标题需复核 |
| Claude AI Bible | 1 | needs_review | 章节与小节结构复核 |
| Enterprise Guide for Generative AI | 1 | needs_review | 目录与标题层级复核 |
| Harness Patterns for Agentic AI | 1 | needs_review | 章节、小节与前置内容复核 |
| Master Manus AI | 1 | needs_review | 仅有 1 个标题，需恢复正文结构 |
| Mastering AI Agents - Evaluation Guide | 1 | needs_review | 章节与小节结构复核 |
| Mastering AI Agents - Practical Handbook | 1 | needs_review | 原始标题标识异常，需检查正文结构 |
| Mastering LangChain and LangGraph | 1 | needs_review | 大量章节标题层级与代码示例复核 |
| Mastering RAG for AI Agents | 1 | needs_review | 前言、章节与小节结构复核 |
| Next-Gen Chatbots and RAG | 1 | needs_review | 仅有 1 个标题、512 条图片引用，需重点核实内容是否以图片为主 |
| Practical Multi-Agent AI Systems | 1 | needs_review | 多层标题语义与章节结构复核 |
| Systems Thinking for Agentic AI - Architect Guide | 1 | needs_review | 章节与小节结构复核 |
| Systems Thinking for Agentic AI - RAG and MCP | 1 | needs_review | 章节编号和标题结构复核 |
| The Agentic Enterprise | 1 | needs_review | 前置内容、章节与小节复核 |
| The Bible of Agentic AI Systems | 1 | needs_review | 大量章节标题与代码示例复核 |
| The Rise of AI Agents | 1 | needs_review | 章节标题与小节层级复核 |
| Ultimate Multimodal Transformer Models | 1 | needs_review | 标题页、作者页、章节层级复核 |
| 构建Agentic AI系统 | 1 | needs_review | 3 条缺失图片占位引用，另需检查 64 个原始标题 |
| 榨书 | 1 | needs_review | 目录、列表、表格及正文排版复核 |

## 当前结论

- 目录迁移：通过。
- 30 个书籍目录名称精简：通过。
- 主 Markdown 入口命名：通过。
- 书名 H1 与第一轮标题层级规范化：31/31 通过客观 H1 检查。
- 图片引用完整性：修改前后引用不变；3 条原始占位资源缺失，已明确登记。
- 完整 R3.1 格式化：尚未通过；31 份书稿均保留 `needs_review`，不伪报完成。
- 下一轮应逐本完成章节语义复核、段落与列表表格修复、OCR/广告清理、图片处理和最终渲染验收。

## 历史初始盘点记录（2026-12-11，来自临时分支）

> 本节保留 `chore/temp-books-markdown-normalization` 原始提交 `ad49f39226a110decb6c697d5023a415e3b5feb7` 的初始状态快照。`blocked_before_processing` 只代表该提交当时的状态；当前进度以本文前面的目录迁移、第一轮修复结果和逐本状态为准。

- 原始任务：电子书 Markdown 按统一规范 R3.1 进行整理。
- 当时状态：`blocked_before_processing`；原始书稿未修改，尚未开始批量处理。
- 初始 Git Tree 盘点：`temp-book/` 下目录节点 60 个、书籍目录 30 个、Markdown 文件 31 个、Markdown 总体积约 14.24 MiB、Git Tree 项目 2540 个。
- 初始抽查样本：《AI Agent开发与应用：基于大模型的智能体构建》（仅抽查 1 本，不代表其余书稿）。
- 样本中记录的格式问题：元信息字段粘连、章节标题未使用 Markdown 标题、小节编号与标题分离、部分章节结构仍为普通文本，以及需要逐项核对的图片引用。
- 当时的执行阻塞：原分支记录本地 CodexPro 工作区连接失败，无法启动本地执行器或子 Agent；为避免未经逐本审查的批量改写，没有修改原始书稿或删除图片资源。

以上记录仅用于保留本轮工作的起点、原始盘点数据和决策背景，不应被解释为当前仍处于阻塞状态。
