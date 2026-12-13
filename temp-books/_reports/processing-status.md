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


## R3.1 第二轮格式化记录（2026-12-12）

### 本轮范围与边界

- 基于 `main` 当前版本执行，扫描 `temp-books/` 下全部 31 份书稿 Markdown（30 个书籍子目录中的 `index.md`，以及根目录的 `构建Agentic AI系统.md`）；`_reports/` 不计入书稿数量。
- 本轮是增量格式修复，不代表 31 份书稿已全部通过 R3.1。
- 仅对代码围栏外、能够高置信识别的行首列表标记和标题结构进行修改；没有总结、压缩或改写作者正文。
- 未删除图片文件，未改名图片，未改动图片引用路径。

### 本轮实际完成

1. **列表语法归一化：** 18 份文档共规范化 5,412 行列表标记，包括行首项目符号、明确的转义有序列表编号，以及上下文可确认的短横线子列表。其余 13 份文档在本轮未发现需要执行这类高置信修改的行，不据此判定它们已通过完整格式验收。
2. **《Agentic Artificial Intelligence》：**
   - 移除已由正文结构覆盖的顶部目录块（184 行）。
   - 合并 19 组被拆开的 Part / Chapter 编号与标题。
   - 将 556 处原有独立粗体主题行恢复为 Markdown 标题层级。
   - 当前标题数量：H1 1、H2 14、H3 96、H4 402、H5 45、H6 0；未发现标题层级跳级。
   - 54 条图片引用保持不变。
3. **《Master Manus AI》：**
   - 将 225 个有明确结构证据的纯文字标题恢复为 Markdown 标题：H2 29、H3 197。
   - 清理 13 行孤立反斜杠转换杂质，并拆分 1 处与正文粘连的转义标题标记。
   - 同步规范化 813 行列表标记；2 条图片引用保持不变；未发现标题层级跳级。
4. **《Building AI Agent Platforms》：**
   - 将 18 条目录章节项转换为真正的 Markdown 无序列表。
   - 将 17 个误用 H6 的 Warning / Note / Tip / Figure / Example 标签恢复为正文标签或图注；当前 H6 为 0。
   - 14 条图片引用保持不变。
5. **根目录《构建Agentic AI系统.md》：** 规范化 743 行列表标记；原有 3 条缺失图片资源引用仍予保留，没有猜测图片内容或删除引用。

### 列表处理文件明细

| 文件 | 规范化列表标记行数 |
|---|---:|
| `AI Agent Mastery/index.md` | 12 |
| `AI Agent Skills for Claude Codex and Beyond/index.md` | 48 |
| `AI Agents and Applications/index.md` | 33 |
| `AI Agents in Action/index.md` | 136 |
| `AI Strategy 2025/index.md` | 184 |
| `Agentic AI for Cybersecurity/index.md` | 34 |
| `Agentic Artificial Intelligence/index.md` | 791 |
| `Claude AI Bible/index.md` | 11 |
| `Enterprise Guide for Generative AI/index.md` | 1,131 |
| `Master Manus AI/index.md` | 813 |
| `Mastering AI Agents - Evaluation Guide/index.md` | 134 |
| `Mastering AI Agents - Practical Handbook/index.md` | 975 |
| `Mastering LangChain and LangGraph/index.md` | 11 |
| `Mastering RAG for AI Agents/index.md` | 47 |
| `Systems Thinking for Agentic AI - Architect Guide/index.md` | 35 |
| `Systems Thinking for Agentic AI - RAG and MCP/index.md` | 266 |
| `The Bible of Agentic AI Systems/index.md` | 8 |
| `构建Agentic AI系统.md` | 743 |
| **合计** | **5,412** |

### 图片与待复核状态

- 本轮没有取得全部图片资源的可视化证据，因此**没有声称完成图片 OCR、图片分类或逐图验收**。
- 《Next-Gen Chatbots and RAG》中的 512 条图片引用仍待逐图识别；本轮没有删除或替换。
- 《构建Agentic AI系统.md》中的 3 条缺失图片引用仍待补充原图后复核。
- 所有本轮未实际检查的图片、表格、OCR 疑点和内容级结构问题继续保持待复核状态。

### 后续未完成项

- 对其余书稿继续进行语义标题层级、纯文字标题恢复和标题粘连检查。
- 逐本检查错误换行、段落粘连、表格、页眉页脚、转换杂质及高置信广告片段。
- 获取可访问的图片资源后，按 R3.1 完成图片分类、文字图片转写、引用映射和剩余资源验收。
- 对 31 份书稿执行完整内容级终检；只有确定缺陷为 0 且图片引用验收通过，才可标记为最终通过。

**本轮结论：** 已完成 18 份书稿的列表语法归一化，并对 3 份重点书稿完成标题 / 图注专项修复；这是部分格式化成果，不是全库 R3.1 完工声明。


## R3.1 第三轮：当前 main 内容级结构复核检查点（2026-12-12）

### 基线与范围重新确认

- 本轮读取时的 main HEAD：`ff6888196120c37f012a41b365614d0a7dfcac72`。
- 目标目录递归 Git Tree：`temp-books/` 下共 31 份书稿 Markdown（30 个子目录入口 + 1 个根级书稿），另有本报告；没有把报告计入书稿。
- 本轮按当前 main 内容重新读取了全部 31 份书稿，并执行代码围栏外的结构诊断：H1–H6 分布、图片引用语法数量、长行、显式章节候选和前置内容样本。
- Git Tree 显示目标范围内有 2,449 个图片资源文件。按 Markdown 图片语法逐本计数，本轮 31 份书稿合计检测到 2,655 条引用出现次数（不是去重路径数）。该数字是语法盘点，不代表每条引用已映射到实际文件，也不代表图片已完成视觉分类或 OCR。
- 《Next-Gen Chatbots and RAG》当前版本检测到 499 条 Markdown 图片引用、511 个书籍目录内图片资源文件。旧报告中的 512 条引用不能继续作为当前数量；需以本次当前文件计数为准。GitHub 最新提交已对部分页面开展文字转写，但剩余图片仍未逐张视觉验收。
- 《构建Agentic AI系统.md》当前仍有 3 条占位图片引用（image 两处、chart 一处）；不删除、不猜测，继续登记待复核。

### 当前内容诊断发现（尚未擅自自动修复）

以下为本轮实际读取当前文本后发现的高风险位置。区分“可直接证明的结构问题”和“需要结合原书/上下文确认的候选”，不把诊断脚本输出直接等同于语义验收。

| 书稿 | 当前证据 | 判断 / 后续处理 |
|---|---|---|
| `AI Agent Mastery/index.md` | 当前 293 个 H3；其中版权年份、版权声明、出版信息、免责声明、目录等前置元数据也被标成 H3；代码示例附近还出现疑似整段代码被标题化的行 | 明确存在前置元数据标题层级污染；代码示例相关行须结合围栏和原文逐段核对 |
| `AI Strategy 2025/index.md` | 991 行正文仅检测到 1 个 H1，未检测到 H2–H6；前置内容含普通文本目录 | 长文正文结构缺失为高风险确定问题；具体章节标题锚点需逐段识别，不能批量把短句升级为标题 |
| `AI Agents and Applications/index.md` | 多个 Part、目录项和目录页码行被识别为 H2/H3；存在多条异常长 OCR 行 | 目录与正文标题混杂、长行待修复；需先定位正文起点，再恢复实际章节层级 |
| `Agentic AI for Cybersecurity/index.md` | 当前存在 113 个 H6、186 个 H5；目录中的 Part/Chapter 条目也处于深层标题 | 深层级结构明显需要逐章校准；不能简单整体下移或整体提升 |
| `Agentic AI For Dummies/index.md` | List of Tables、List of Illustrations、目录内容使用 H3 等标题标记；正文有 Part / Chapter 分组 | 前置目录结构与正文结构需分离；需防止目录项误作正文标题 |
| `Mastering AI Agents - Evaluation Guide/index.md` | 前置目录中 Chapter 1–5 及其主题使用 H3；正文中另有独立的 CHAPTER 标记 | 目录项与正文章节锚点需区分；不能仅凭目录项补建正文标题 |
| `Mastering AI Agents - Practical Handbook/index.md` | H1 后存在疑似哈希标识作为 H2；目录章节编号与正文标题层级混合 | 哈希行和目录层级需核对；不得将哈希误作章节标题 |
| `Mastering LangChain and LangGraph/index.md` | 前置目录/书名副标题被用作 H2/H3；正文出现损坏的章节文本（例如 “Chapter 4 Generatingcs”）及 OCR 残片候选 | 章节标题和 OCR 损坏需逐处修复，保留代码与正文 |
| `The Bible of Agentic AI Systems/index.md` | 目录被压成多条超长 H3；封面书名被拆成两个 H3 | 目录结构和封面标题误识别问题明确，需要恢复语义结构 |
| `Systems Thinking for Agentic AI - RAG and MCP/index.md` | 前置内容、目录项与页码被标为 H3；正文章节层级需重新区分 | 目录污染候选，需与正文逐章对照 |
| `构建Agentic AI系统.md` | 中段仍有 `## 目录`；章节目录与正文章节重复；存在一条完整解释句被错误标记为 H2；3 条占位图片引用无资源 | 目录残留及错误标题为确定缺陷；占位图片为资源缺失阻塞，保留原引用 |

### 本轮暂未完成的工作

- 本轮未对 31 份书稿执行未经上下文核实的批量改写，避免把目录、图注、代码、正文短句错误升级为标题。
- 当前 GitHub 连接可读取 Markdown 与 Git Tree，但不能直接读取仓库中的二进制图片内容。因此，不能声称已完成 2,449 个图片文件的视觉分类、OCR、逐图转写或可打开性验证。
- 图片资源映射仍须进一步逐路径核验；当前引用出现次数与资源文件数不相等，不能据此推断断链数或冗余数。
- 列表、表格、段落粘连、OCR、广告、繁简转换和渲染效果仍未完成 31 本逐本验收。
- 本节记录的是第三轮内容诊断检查点，不代表已完成全库修复；所有尚未完成的书稿继续保持 `needs_review`，不得改为 `passed`。

### 本轮状态结论

- 当前书稿扫描：31/31。
- 结构诊断：31/31 已读取并扫描。
- 完整 R3.1 内容级验收：0/31 可据本轮证据宣告通过。
- 图片视觉处理：未完成；二进制图片无法通过当前 GitHub 文本读取接口直接检查。
- 已确认仍有结构问题的书稿：至少上述表格列出的书稿；其他未列出的书稿也不能因未发现诊断信号而视为通过。
- 不覆盖任何历史提交；本记录只追加当前审计事实和未完成边界。


## R3.1 第四轮：首本实际内容修复记录（2026-12-12）

### 《AI Strategy 2025》实际修改

文件：`temp-books/AI Strategy 2025/index.md`

基于当前 main 原始 Blob `7e756d5197265d2d1f0684e2a046ff11ef5ce716` 执行修复，提交：`44a700839c597af3c50c74b5ddea756971bcd065`。

本轮完成：

1. 删除开头重复目录块 29 行。目录所列第 1–5 章均在正文中有对应内容，目录项没有被当成正文标题。
2. 恢复正文语义标题 96 处：H2 6 个、H3 11 个、H4 28 个、H5 51 个；保留唯一 H1 作为书名。
3. 恢复章节结构：书名 → Book Description / 第 1–5 章 → 章内小节 → 主题分组 → 具体提示或主题。
4. 修复标题编号与标题文字之间的 Markdown 标记；统一标题与正文之间的空行。
5. 修复一处明显的标题 OCR 空格错误（`User- Centered` → `User-Centered`）。
6. 修复两处明显的 OCR / Markdown 粗体切割残片：`D****evel**op` → `Develop`；`J****en**s Polomski` → `Jens Polomski`。
7. 未改写正文观点、未删除正文段落、未移动或删除任何图片引用。

### 读回验收

提交后重新从 GitHub main 读取文件，结果如下：

- H1–H6：`1 / 6 / 11 / 28 / 51 / 0`。
- 标题层级跳级：0。
- 标题行与下一行正文之间缺少空行：0。
- 图片引用：10 次，去重路径 9 个；递归 Git Tree 中 9 个路径全部存在，缺失引用 0。
- 图片文件尚未进行视觉打开、内容分类或 OCR；所有图片引用保持原样，因此不能宣称图片处理通过。
- Markdown 表格行候选：0。
- 超过 1,800 字符的异常长行：0。
- 页面标记 / 转换标记候选：0。
- Unicode 行首项目符号候选：0。
- 文件读回字符数：68,445；行数：986。

### 本书当前状态

**状态：`needs_review`，不是最终 `passed`。**

原因：本轮完成了可证实的目录与标题结构修复，但尚未逐张视觉检查 9 个去重图片资源，也没有完成整本 OCR、段落、广告与所有正文细节的深度复核。不得将标题检查通过扩大解释为整本 R3.1 验收通过。

### 全库进度口径

- 全库书稿：31。
- 已重新扫描：31/31。
- 已执行本轮实际内容修复：1/31（《AI Strategy 2025》）。
- 完整 R3.1 最终通过：仍为 0/31。
- 其余 30 份书稿：继续按各自当前内容和缺陷证据推进；不得因本书修复完成而批量改变状态。


## R3.1 第五轮：第二本书稿的实际结构修复（2026-12-12）

### 《The Bible of Agentic AI Systems》实际修改

文件：`temp-books/The Bible of Agentic AI Systems/index.md`

基于当前 main 原始 Blob `d29c0e62e6fc4485dc1941d1d667bccd3406e11b` 修复，提交：`1863f869767b8a754ed80310cd54b2f283165523`。

本轮完成：

1. 删除重复的顶部目录块 166 行。删除前已确认正文中能够找到 Chapter 1–32 的内容锚点；目录项不再混入正文标题。
2. 将封面拆分标题、作者、版权和版本信息等 5 个误用 H3 的前置元数据恢复为普通文本。
3. 将 Prologue 恢复为 H2。
4. 将 Part I–VI 及其分组说明调整为普通加粗分组标签，避免 Part 标签与 Chapter 标题出现反向层级。
5. 合并 50 处被拆开的章节 / 小节标题片段，覆盖 Chapter 标题及有明确续接证据的编号小节标题。
6. 将 59 个误用 H2 的编号小节降为 H3；将 3 个错误消息 / 故障标题降为 H3。
7. 将此前误用 H3 的 Chapter 3、Chapter 11、Chapter 26 恢复为 H2。
8. 未删除图片引用、未修改图片路径、未删除图片文件；未总结或改写作者正文。

### 读回验收

提交后重新从 GitHub main 读取文件：

- H1–H6：`1 / 35 / 871 / 0 / 0 / 0`。
- H2 主结构：Prologue、Chapter 1–32，以及当前原稿中的 API Reference / Appendix C 入口。
- 标题层级跳级：0。
- 标题后缺少空行：0。
- 顶部希腊文目录标记 `Πίνακας περιεχομένων`：0。
- 图片引用：73 次、73 个去重路径；当前 Git Tree 缺失路径：0。
- 图片引用和文件均未因本轮修复而减少；未进行视觉打开、分类或 OCR。
- 页面 / 转换标记候选：0。
- 文件读回字符数：380355；行数：8。

### 本书当前状态

**状态：`needs_review`，不是最终 `passed`。**

仍需深度复核的事项：

- 多处代码示例仍存在未正确围栏化或 OCR / HTML 转换残片，不能把 871 个 H3 全部视为已通过语义审查。
- 需要逐章检查标题与正文粘连、代码块、列表和表格结构。
- 图片虽已通过路径存在性核验，但尚未进行视觉分类和文字图片 OCR。
- Appendix A–D 的入口与内部层级仍需进一步核对。

### 全库进度口径

- 全库书稿：31。
- 已重新扫描：31/31。
- 已执行实际内容修复：2/31（《AI Strategy 2025》《The Bible of Agentic AI Systems》）。
- 完整 R3.1 最终通过：仍为 0/31。
- 其他 29 份书稿：继续按当前内容和缺陷证据推进；未因本轮修改而改变状态。

## 2026-12-13 R3.1 增量批次审计（最近导入）

### 本轮范围与边界

- 仓库：`shopable-ai/VizTell`，分支：`main`，目录：`temp-books/`。
- 本轮针对最近导入的 6 本新 Markdown 书稿执行 R3.1 结构修复；不是对整个 `temp-books/` 的 67 本书做全量重审。
- 最近导入批次另向既有《An Illustrated Guide to AI Agents》目录新增 207 个图片文件；该书原有 Markdown 未在本轮改写，单独记录图片资源与待复核问题。
- 当前目录扫描：书籍目录 67 个；Markdown 文件 71 个（包含报告及根层 Markdown）。历史报告中的 31 本统计属于旧批次基线，不代表当前目录总量。

### 六本新书的格式修复结果

标题数量按 Markdown 围栏代码块之外的实际标题行统计，顺序为 H1/H2/H3/H4/H5/H6。

| 书稿 | H1/H2/H3/H4/H5/H6 | 图片引用 / 唯一图片 | 缺失引用 | 结构状态 |
|---|---:|---:|---:|---|
| AI Agents with MCP | 1/21/81/85/86/39 | 256 / 41 | 0 | 第一轮修复；章节、示例与索引层级已校准 |
| AI Security Engineering | 1/9/8/15/3/0 | 2 / 1 | 0 | 第一轮修复；仍有 3 条出版制作注释待判断与处理 |
| AI for Automation vs AI as Agents | 1/47/90/0/0/0 | 2 / 1 | 0 | 第一轮修复；恢复 42 个目录锚点、编号小节及列表标记 |
| AI-Native Software Engineering | 1/7/15/77/4/0 | 8 / 8 | 0 | 第一轮修复；合并拆分标题、修复正文粘连与错误标题 |
| Agent-Powered Growth | 1/17/53/38/0/0 | 10 / 10 | 0 | 第一轮修复；恢复 9 章标题，清理目录、页码和索引标题 |
| Agentic GraphRAG | 1/18/37/55/163/275 | 27 / 26 | 0 | 第一轮修复；恢复 Part I–IV、Chapter 1–8，规范图注与出版注释 |

### 图片资源核验

- 六本新书共检查 305 条 Markdown 图片引用、87 个唯一图片资源；当前仓库中全部可解析，缺失引用为 0。
- 本轮没有删除任何图片文件或图片引用；避免在没有完成逐图 OCR 与语义核验时误删图表、截图或插图。
- 图片引用路径核验已通过；逐图视觉分类与文字转写尚未全部完成，因此图片处理状态不能标记为全部 `passed`，仍需后续图片专项复核。

### 既有《An Illustrated Guide to AI Agents》资源增量

- 最近导入新增 207 个图片文件；当前该书 Markdown 共引用 385 张唯一图片，全部路径存在，缺失引用为 0。
- 抽样查看的图片以图示/架构图为主，另发现公式图及含文字的提示词截图；原图全部保留。
- 该书当前 Markdown 仍有大量标题误识别：围栏代码块外检测到 7 个 H1 和 846 个 H2，H2 中混有代码行、图注、引用资料和正文句子。该书未纳入本轮自动重排，状态为 `needs_review`，不能视为 R3.1 格式通过。
- 该书有 385 张图片，是后续章节拆分与网页按需加载优化的高优先级候选；拆分属于独立的文档交付/渲染策略，不在本轮 R3.1 格式修复范围内。

### 本轮验收结论

- 六本新 Markdown：书名 H1 唯一；章节层级已恢复；图片引用路径无悬空；标题层级跳级检查通过。
- 数量口径：本轮目标批次 6/6 本已完成第一轮格式修复；按 R3.1 第八、十节的完整内容与图片处理标准，最终验收通过 0/6。本轮没有完成 temp-books 全库 71 份 Markdown 的全量内容级审计。
- 图片：所有原图与引用均保留；未完成的逐图 OCR / 分类明确登记为待复核。
- 《An Illustrated Guide to AI Agents》：资源路径通过核验，但 Markdown 结构与逐图审查未通过，保持原文件不改，列入后续专项处理。
- 本记录只证明上述增量范围的处理结果，不代表 `temp-books/` 全部书稿均已重新审计。

## 2026-12-13 R3.1 全库复扫与第二轮实际修复

### 当前盘点口径

- 仓库：`shopable-ai/VizTell`；分支：`main`；范围：`temp-books/`。
- 当前书籍目录：67 个。
- 当前书稿 Markdown：70 份；另有本处理报告，因此目录内 Markdown 合计 71 份。
- 当前图片资源文件：5,746 个。
- 本轮按当前 Git Tree 重新枚举并对 70 份书稿 Markdown 做静态结构扫描；不使用旧进度名单、修改时间或历史提交代替当前内容检查。
- 静态扫描覆盖标题数量、标题深度、目录候选、超长行、显式章节标记、Markdown 图片引用及相对路径映射。它是全库分诊，不等同于逐本逐图完成 R3.1 深度验收。

### 本轮实际修改的 8 份书稿

| 书稿 | 实际修改 | 读回结构 / 资源核验 |
|---|---|---|
| AI Security Engineering | 删除 8 条明确的出版制作 / 占位 HTML 注释；将 4 个 Tip / Note / Warning 误用标题改为正文提示标签 | H1/H2/H3/H4/H5：1/9/4/15/3；2 条图片引用保留 |
| AI Agents with MCP | 将 107 个后接代码围栏的 Example 标题改为加粗代码示例说明，避免示例标题污染章节目录 | H1–H6：1/21/81/85/26/4；256 条图片引用保留 |
| Agentic GraphRAG | 将 107 个后接代码围栏的 Example 标题改为加粗代码示例说明 | H1–H6：1/18/37/55/162/169；27 条图片引用保留 |
| An Illustrated Guide to AI Agents | 将书名、Part I/II、Chapter 1–10、章内小节重新分层；修复图注、NOTE、代码行及完整句子误用标题的问题 | H1–H4：1/32/10/648；385 条图片引用全部保留 |
| The Enterprise Data Catalog | 恢复书名 H1；修复重复书名、出版元数据及不可用章节目录项；将 21 个完整句子 / 引导句误用标题改回正文 | H1/H2：1/20；图片引用保留 |
| 《解决问题的万能逻辑》 | 移除已由正文覆盖的顶部目录；恢复书名、部分、章节、编号小节及嵌套层级；清理 2 处重复部分页眉 | H1–H5：1/5/21/85/19；无图片引用 |
| Designing Multi-Agent Systems | 依据原始目录与正文逐项匹配，删除顶部重复目录后恢复 165 个正文标题 | H1/H2/H3：1/19/146；54 条图片引用保留 |
| 社会运行的四大核心逻辑 | 依据目录恢复 10 个章节和 60 个编号小节；拆分章节标题与相邻正文粘连，合并有原文依据的跨行标题片段 | H1/H2/H3：1/10/60；无图片引用 |

**本轮图片处理边界：**上述书稿的图片引用和图片文件均未因标题修复而删除或改名。对图片的视觉分类、文字 OCR、图表关系核验尚未全部完成；不能据此宣称这些书稿已通过完整 R3.1 图片验收。

### 全库静态扫描发现的待处理队列

以下是当前内容中可直接观察到的高风险标题结构候选，必须逐本依据原文语义修复，不能简单把所有 H1 批量降为 H2：

- `Prompting Generative AI for Intelligent Applications`：841 个 H1 候选。
- `Untangling AI`：150 个 H1 候选。
- `Spec-Driven AI Engineering`：80 个 H1 候选。
- `CrewAI Practical Guide`：53 个 H1 候选。
- `MASTER CLAUDE CODE IN 7 DAYS`：44 个 H1 候选。
- `Generative AI with Python`：32 个 H1 候选。
- `Principles of Building AI Agents`：29 个 H1 候选。
- `The AI Engineers Handbook`：25 个 H1 候选。
- `Building Multimodal Generative AI`：24 个 H1 候选。
- `Claude Code for Product Managers`：21 个 H1 候选。
- `Hermes Agent for Dummies`：19 个 H1 候选。
- `Mastering LangChain and LangGraph`：16 个 H1 候选。
- `Autonomous Minds`、`RAG with Python Cookbook`：各 15 个 H1 候选。
- `The Power of Agentic AI`：14 个 H1 候选，同时有大量 H2 候选。
- `Transformers and Large Language Models`：13 个 H1 候选。
- `大模型应用开发`：11 个 H1 候选。
- `赚钱思维`：10 个 H1 候选。
- `Building Agentic AI Workflows`：8 个 H1 候选。
- `Building AI Systems with Python`、`The Enterprise Data Catalog`、`《解决问题的万能逻辑》`、`社会运行的四大核心逻辑` 等曾存在 H1 缺失或标题结构缺失；其中本轮已修复的书稿见上表。

这里的“H1 候选”是结构异常信号，不代表所有候选标题都应使用 H2；Part、Chapter、Section、前言和附录必须分别裁决。

### 图片与扫描版书稿待复核

- `解决问题的策略与技能`：当前 Markdown 无可识别章节标题，含约 310 条图片引用；需要取得并读取原图后再做 OCR 和结构恢复。
- `深入浅出AI智能体`：当前 Markdown 缺少正文标题结构，含约 672 条图片引用；需要图片级核验，不能凭文件名推断内容。
- `Mastering AI with Python`：当前 Markdown 主要由图片引用构成，约 227 条；需要原图 OCR 与正文位置核对。
- `构建Agentic AI系统.md`：发现 3 个不能映射到仓库图片文件的占位引用（`image` × 2、`chart` × 1），标记 `needs_review`；未擅自删除或替换。
- 对其余可解析的本地图片引用，静态路径扫描未发现其他悬空路径；这不代表图片实际可读、内容正确或 OCR 已通过。

### 本轮状态与后续执行原则

- 当前已对 70/70 份书稿 Markdown 完成一次静态结构分诊。
- 本轮实际修改：8 份书稿；已读回验证标题结构与图片引用数量。
- 完整 R3.1 最终通过：**仍为 0/70**。原因是尚未完成每本书的完整正文语义核对、广告残留审查、所有图片视觉分类 / OCR、表格和列表渲染验收。
- 后续优先按“明确结构缺陷 → 有 TOC 可恢复的正文 → 图片密集 / 扫描版书稿 → 其余复核候选”分批推进。
- 已修复的书稿不重复做无意义改写；后续只依据当前内容和新的证据继续修复。
- 任何图片引用变化都必须对应逐图记录；任何无法确认的正文或图片都保留并标记 `needs_review`，不得为了报告显示完成而强行删除或猜测。

## 2026-12-14 R3.1 增量复审与结构修复

### 本轮范围与核验口径

- 仓库：`shopable-ai/VizTell`；分支：`main`；目标目录：`temp-books/`。
- 本轮不是重新格式化全部 70 本，而是针对上一轮高风险队列中的书稿，以及最近新增的六本书稿，按当前文件内容做增量复审。
- 最近新增六本书稿共检查 305 条 Markdown 图片引用、87 个唯一图片资源；当前 Git Tree 中全部可解析，缺失引用为 0。
- 本轮未删除、改名或移动任何图片文件，也未减少任何图片引用。图片路径可解析不等于图片视觉分类、OCR 或内容准确性已经通过。

### 本轮实际修复的 2 份书稿

| 书稿 | 实际修复 | 读回验收 |
|---|---|---|
| Spec-Driven AI Engineering | 将原书名恢复为唯一 H1；删除已由正文覆盖的顶部重复目录（170 行）；合并 Part I–VII 标题与分组名；合并 Chapter 1–30 编号与章节名；恢复前言、章节、小节、章末结构和 Appendix A–S 层级；将 HTML 表格中的两条 Shell 注释从伪标题恢复为普通文本；将误用标题标记的装饰分隔线恢复为水平分隔线 | H1–H6：1/16/51/475/48/0；无标题跳级；30 个章节、7 个 Part、19 个 Appendix 条目；95 条图片引用、94 个唯一路径；本地图片路径缺失 0 |
| AI-Native Software Engineering | 将重复书名 H2 改回普通出版元数据；拆分作者署名与版权信息；将 Brief Table of Contents 中 10 个章节/前言条目统一恢复为真正的 Markdown 无序列表，保留所有 unavailable 状态，避免把目录项误作正文标题 | H1–H6：1/5/12/77/4/0；无标题跳级；8 条图片引用、8 个唯一路径；本地图片路径缺失 0 |

### 最近新增六本书稿的当前复查

- `AI Agents with MCP`：唯一 H1；256 条图片引用、41 个唯一路径，缺失 0；本轮未发现足以支持再次改写的明确标题缺陷。
- `AI Security Engineering`：唯一 H1；2 条图片引用、1 个唯一路径，缺失 0；仍有出版制作说明候选，未凭猜测删除。
- `AI for Automation vs AI as Agents`：唯一 H1；2 条图片引用、1 个唯一路径，缺失 0；本轮未发现需要再次改写的明确标题缺陷。
- `AI-Native Software Engineering`：已按上表完成增量修复。
- `Agent-Powered Growth`：唯一 H1；10 条图片引用、10 个唯一路径，缺失 0；本轮未发现需要再次改写的明确标题缺陷。
- `Agentic GraphRAG`：唯一 H1；27 条图片引用、26 个唯一路径，缺失 0；仍存在较深的 H5/H6 结构。部分标题确实呈现从属关系，因此本轮不机械压平，保留为语义复核候选。

### 当前状态与待处理队列修正

- 本轮新增实际修复 2 份书稿，均已从 GitHub 重新读回，并核对标题层级和图片引用路径。
- 上一轮高风险队列中的 `Spec-Driven AI Engineering`（当时记录 80 个 H1 候选）已完成结构修复；该旧计数仅作为历史扫描记录，不再代表当前文件状态。
- `Untangling AI`、`Prompting Generative AI for Intelligent Applications` 等其余高风险书稿仍待逐本按目录和正文语义处理；不得批量将所有 H1 降级，也不得仅凭标题数量判定格式错误。
- 本轮未对 70 份书稿做完整逐本逐图验收。完整 R3.1 最终通过仍为 **0/70**；这表示尚未完成全部正文语义、广告残留、图片视觉分类与 OCR、表格/列表渲染等验收，不代表 70 本全部格式错误。
- 下一轮应优先处理仍有明确结构缺陷且可由原书目录恢复的书稿；图片内容不清、标题归属不确定时保留原文与图片，并标记 `needs_review`。



## 2026-12-14 R3.1 增量修复批次 2：章节层级、重复目录与图片文字转写

### 执行范围与基线

- 仓库：`shopable-ai/VizTell`；分支：`main`；目录：`temp-books/`。
- 本轮基于 main HEAD `7fc416f18317abbcf39b60ca6bfb90e191a2a4a9` 读取原始文件；只修改本节列出的两份书稿及本报告。
- 本轮目标是修复当前内容中有直接证据的结构问题，不重新格式化全库，不覆盖此前已完成的书稿，也不以历史报告或文件修改时间代替当前内容检查。

### 本轮实际修复

| 书稿 | 实际修改 | 当前结构读回 |
|---|---|---|
| Prompting Generative AI for Intelligent Applications | 将书名 Setext 标题规范为唯一 H1；依据各章 `Structure` 大纲将 20 组 `CHAPTER N + 章节名` 合并为 H2；按原大纲将章节主题分为 H3/H4/H5；将作者名和 GitHub 资源链接恢复为普通元数据/链接；删除明确的赠书、SkillShelf 会员、出版社目录二维码、作者征稿和书评营销区块；保留 Errata、PIRACY 和代码资源下载页 | H1–H6：1/29/275/508/3/0; 20 个章节 H2；标题跳级 0；图片引用 52 次 / 50 个唯一资源；缺失路径 0 |
| MASTER CLAUDE CODE IN 7 DAYS | 补回唯一书名 H1；删除正文已覆盖的顶部重复目录；将 Day 1–7 及主题改为分组标签，不挤占章节层级；将现有章节标题归一到 H2，章内标题下移到 H3/H4；补回原文中未加 Markdown 标记的 Chapter 4 标题；将 3 条装饰性下划线改为水平分隔线；将 2 段误用 H2 的章节过渡文字恢复为正文 | H1–H6：1/40/155/69/0/0; Day 分组标签 7 组；标题跳级 0；图片引用 168 次 / 162 个唯一资源；缺失路径 0 |

### Prompting Generative AI 图片复核

- 原始图片：53 个唯一资源；原始 Markdown 图片引用 55 次。
- 本轮逐一视觉查看了 53 个唯一图片资源：包括封面/品牌与二维码资源、章节示意图、流程图、界面截图。
- 删除营销区块后，移除 3 条营销图片引用（`cqr.jpg`、`tick.jpg`、`skill.jpg`）；没有删除仓库中的二进制图片文件。
- 当前保留图片引用 52 次、50 个唯一资源；所有引用路径均存在。3 个不再引用的营销图片文件保留为源资源，没有擅自删除。
- 对 Figure 3.4、Figure 5.3、Figure 9.1–9.6 共 8 张含文字的界面/对比截图补充了可辨识文字转写，并保留原图。
- Figure 17.1–17.4 的代码/界面截图仍有未逐项转写文字，已在原图旁标记 `needs_review`；原图保留。

### MASTER CLAUDE CODE 图片与章节缺口

- 168 条图片引用、162 个唯一图片资源均可映射到当前 Git Tree；本轮没有删除或改名图片。
- 这 162 个图片资源尚未完成逐图视觉分类、OCR 和内容核验，不能将图片验收标记为通过。
- 原稿从 Chapter 13 跳至 Chapter 15；正文多处提及 Chapter 14，但当前正文和原目录均未提供 Chapter 14 的完整章节内容。本轮只修复可确认的 Chapter 4 标题，不补写或虚构 Chapter 14，继续标记为待复核。

### 验收边界与当前状态

- 两份修改后的 Markdown 均已完成代码围栏感知的标题统计；唯一 H1、标题层级无跳级、图片引用路径检查通过。
- 本轮没有宣称这两本书完整通过 R3.1：仍需继续检查表格/列表渲染、正文内容完整性及待复核截图；MASTER CLAUDE CODE 还存在 Chapter 14 缺口和 162 个未完成视觉/OCR 的图片资源。
- 本轮未修改其余 68 份书稿；全库完整 R3.1 最终通过仍为 **0/70**。这表示全库尚未完成逐本逐图终检，不代表 70 本均存在格式错误。

## 2026-12-14 R3.1 增量修复批次 3：Untangling AI 章节层级恢复

### 执行范围与基线

- 仓库：`shopable-ai/VizTell`；分支：`main`；目标目录：`temp-books/`。
- 本轮只修改 `Untangling AI` 的主 Markdown 与本报告；未对其余书稿重复格式化。
- 修复前该书围栏代码块外存在 150 个 H1、820 个 H2，书名本身却没有唯一 H1；六个主章节的层级不一致。
- 依据该书自身顶部目录与正文中的 Chapter 1–6 标记恢复结构；不补写原书缺失内容。

### 本轮实际修复

| 项目 | 修复结果 |
|---|---|
| 书名 | 恢复唯一 H1：`Untangling AI` |
| 前置目录 | 删除已被正文完整覆盖的顶部文字目录 |
| 主章节 | 将 Chapter 1–6 统一恢复为 H2，并保留原书章节名称 |
| Introduction | 恢复为 H2；介绍部分的 0.1–0.4 编号主题恢复为 H3 |
| 章节内部 | 依据编号章节和上下文，将主要小节归一为 H3，所属子标题归一为 H4 |
| 拆分标题 | 合并 18 处有相邻标题证据的跨行标题；恢复若干被误识别为标题的正文、引用和表格标签 |
| 列表 | 将可确认的行首项目符号标题转换为 Markdown 列表/普通标签 |
| 图片 | 不改名、不移动、不删除图片资源；图片引用路径保持原样 |

### GitHub 读回与资源核验

- 当前 Markdown 标题数量（围栏代码块外，H1/H2/H3/H4/H5/H6）：`1/11/83/772/0/0`。
- 当前六个主章节均存在，且均为 H2；顶部 `Contents` 目录不再残留。
- 当前图片引用：82 条；唯一图片路径：82 个。
- 当前书籍目录内图片文件：82 个；逐条路径映射缺失：0。
- 本轮没有删除或改名图片引用，也没有删除二进制图片文件。
- 当前文件已从 GitHub 重新读取核对；标题统计与图片路径检查基于写入后的版本。

### 未通过项与后续边界

- 本轮完成的是有明确证据支持的标题层级和结构修复，不代表整本书完整通过 R3.1。
- 仍有部分短标题、表格字段、问题提示、跨页 OCR 断句及索引附近内容需要语义复核；不得把启发式候选直接当作确定缺陷。
- 图片路径均有效，但本轮没有对 82 张图片逐张重新执行视觉分类和 OCR，因此图片内容验收仍为 `needs_review`。
- 当前该书状态：**结构第一轮修复已完成；完整 R3.1 验收未通过，保留待复核。**
- 本轮未修改其余 69 份书稿；全库完整 R3.1 最终通过仍为 **0/70**。这表示全库尚未完成逐本逐图终检，不代表 70 本均存在格式错误。

## 2026-12-14 高风险队列状态更新

- `Prompting Generative AI for Intelligent Applications`：此前静态扫描记录的 841 个 H1 候选已被批次 2 的实际修复取代；该历史数量不再代表当前文件状态。当前结构读回为 H1 唯一，H1–H6：1/29/275/508/3/0。
- `Untangling AI`：此前静态扫描记录的 150 个 H1 候选已被批次 3 的实际修复取代；该历史数量不再代表当前文件状态。当前结构读回为 H1 唯一，H1–H6：1/11/83/772/0/0。
- 下一优先复核候选：`CrewAI Practical Guide`。当前文件仍有 53 个 H1、714 个 H2；顶部 `Sommario` 目录约占前置内容，正文从原文件第 740 行开始。正文中还存在 Part/Chapter 标题粘连、编号小节层级不一致和若干列表/表格伪标题。本轮只完成只读审计，未修改该书；后续须依据正文与目录逐项恢复，不能直接把 53 个 H1 批量降级。
- 其余高风险候选继续以当前文件为准复查；历史扫描数量只作定位线索，不作为当前缺陷数量或完成状态。
