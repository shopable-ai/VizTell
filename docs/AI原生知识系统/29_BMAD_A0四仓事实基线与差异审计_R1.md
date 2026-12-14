# BMAD R1 · A0 四仓事实基线与差异审计

**任务**：AI-NATIVE-KNOWLEDGE-ASSET-BMAD-DISCOVERY-R1  
**基线日期**：2026-12-14  
**分支**：main  
**状态**：只读基线审计完成；不代表 R2.1 Gate 通过或系统已实现  
**Owner**：VizTell

## 1. 审计范围与证据等级

本报告以当前 GitHub main、指定权威文档、PR 状态、GitHub Actions 记录和可访问的仓库文件为证据。只读核查四个仓库；未执行业务代码修改、数据库迁移、PR 合并、电子书正文批量读取或语义 Benchmark。

事实状态统一使用：

- documented：文档定义；
- designed：已有明确方案；
- implemented：存在真实实现；
- tested：存在实际测试执行记录；
- validated：有与目标相匹配的验收证据；
- candidate：候选或待裁决；
- needs_review：证据不足；
- blocked：存在阻断；
- not_started：尚未开始。

测试文件存在不等于测试通过；代码存在不等于目标场景已接入；文档中的目标架构不等于运行系统。

## 2. 四仓当前快照

| 仓库 | main HEAD | 当前定位 | 本轮状态 |
|---|---|---|---|
| shopable-ai/VizTell | 2e07769ab81251f78a15f08e1c175e476590e325 | 通用知识本体、Canonical、来源证据、关系与增量治理 | 文档/Schema 已有；完整运行链未验证 |
| shopable-ai/document-to-markdown-workflow | c069a897920453aa4986aaa84056f117718eb1b7 | 来源内容转换、结构恢复、OCR、图片处理、Artifact 生产 | 转换工具链存在；Ebook Library 仍为 Draft PR |
| shopable-ai/ai-life-system | 0a5b38777fa501e98b9d3192247d36d24dd87d1e | 领域知识包、领域模型和领域 Skill | 本地目录/候选关系存在；语义审查未运行 |
| shopable-ai/shopable-station | 9a5afcb1992f5d9687d7d657b90ab7d4fc649845 | Markdown 阅读、渲染、导航和图片展示 | 图片懒加载实现存在；目标阅读入口接入未验证 |

四仓默认分支均为 main。当前连接具备对 VizTell 的写入权限。本报告只对 VizTell 写入本轮系统级研究成果，不代替其他仓库 Owner 修改其本地实现。

## 3. 权威资料恢复结果

已从 VizTell main 重新读取：

- 00 总览与核心框架；
- 15 需求模式与场景矩阵；
- 16 知识原子、标准知识与关系模型；
- 17 海量知识去重、增量与饱和协议；
- 18 知识价值、学习投入与消费路由；
- 19 知识到 Search / RAG / Skill / Workflow / Agent / 软件的能力路由；
- 20 软件产品需求与系统能力地图；
- 21 验证计划、样本清单与数据边界；
- 22 遗漏、反例与回归测试；
- 23 书籍知识工程、学习与行为转化工作流；
- 24 电子书多产物与 AI 知识编译架构 R1；
- 25 跨仓库知识资产权威与协作治理 R2；
- 26 R2.1 历史恢复与受控验证执行任务书；
- 27 R2.1 执行审计报告与受控试点 Manifest；
- 28 本 BMAD 任务书；
- 90 持续优化母提示词。

现有体系已经包含 17 个 P-L1 专业问题空间、28 个 Requirement Pattern、18 阶段用户旅程、能力地图、知识身份与关系模型、G0–G8 协议、验证计划和书籍场景工作流。本轮不得重新创建第二套问题宇宙或第二套 CanonicalKnowledge。

## 4. 当前关键事实

### 4.1 R2.1 与历史原型

- 27 号报告当前结论仍为 R2.1 = BLOCKED，受控试点 Gate 未通过。
- R3 Demo 可访问版本的结构数据可解析；当前 verify_demo.py 结果为 17/22，5 项失败与原书源文件不可访问及证据回查有关。
- 17/22 不是语义正确率；历史 validation.json 的 22/22 不能替代当前重测。
- 完整旧版 R3 Demo、Guide、705 行完整版提示词及部分原书历史资产仍未恢复为当前可读取、可运行证据。

### 4.2 Ebook Library PR #1

当前重新读取 PR #1：

- 状态 Open、Draft、未合并；
- Head 为 feat/ebook-library-foundation-r1，Head SHA 为 c6f4ad2f9267d3591989e6fbb80ca08c84c237e2；
- 21 个提交，GitHub changed_files 为 190；
- 分支相对当前 main 超前 21、落后 4；
- mergeable=false，mergeable_state=dirty；
- list_pr_changed_filenames 返回 271 条底层路径记录。

27 号报告已逐项审计 81 组旧路径删除/新符号链接添加：81/81 目标存在，44 组内容字节一致，37 组目标内容有变化。目标存在不等于迁移无损。PR 没有可核验的 PR CI run/status，且 apps/ebook-library 目前只有 README 应用骨架。

本轮不合并、不关闭、不修改 PR 分支、不删除分支。

### 4.3 VizTell Schema

当前 schemas 目录有 8 个 JSON Schema。README 中列出的 11 个对象中，以下 3 个文件当前不存在：

- implementation-routing.schema.json
- benchmark-case.schema.json
- validation-manifest.schema.json

此外，SourceVersion、RawFragment、Case/CaseVersion、KnowledgeDelta、SourceFamily、EvidenceIndependenceGroup 等对象仍缺少完整独立 Schema 覆盖。Source/Evidence 中的自由字符串 independence_group 不能替代两个不同对象的正式身份。knowledge_type 包含 case 也不能替代独立 Case 对象。

本轮不创建生产 Schema；先完成对象语义、Owner、生命周期、引用关系和验收定义。

### 4.4 ai-life-system

当前可见本地知识库 Manifest 登记 7 个资产包，其中 6 个标记 public release blocked，6 个标记 external AI upload denied；另有商业使用受限条目。不得把这些目录视为可公开、可商用或可上传到外部模型的数据。

当前 model-catalog.yaml 包含 329 个模型、354 个来源出现记录；其中 67 个 candidate_only、297 个 single_occurrence_not_reviewed、32 个 needs_human_review。model-relation-candidates.yaml 有 15 个 pending_human 关系，semantic_review.status 为 not_run。

最新 main push 的 Repository contract validation 失败。该次日志包含 282 条错误记录：123 条 missing_or_invalid_frontmatter、56 条 frontmatter status 缺失、102 条 H1 数量异常、1 条 prompt_not_executable_asset。该结果是仓库契约校验失败，不是知识语义 Benchmark 失败，也不能由模型候选数量抵消。

### 4.5 shopable-station

apps/web/src/lib/markdown-to-html.ts 的 addImageLoadingHints 默认使用 lazy，支持 eager-first、decoding=async 和显式 loading 属性保留；MarkdownContent.tsx 对生成图片也使用 lazy/async。对应 content-image-loading.test.mjs 存在。

本轮未运行该测试；四仓最新 main commit 中，VizTell、document-to-markdown-workflow 和 shopable-station 均未取得可核验的 Actions run/status。不能将测试文件存在写成测试已通过，也没有证据证明 VizTell 的电子书页面已经接入该渲染链。

## 5. R3.1 内容转换与知识语义的边界

R3.1 是 document-to-markdown-workflow/prompts/ebook-md-电子书统一规范-R3.1.md 中的内容保真、Markdown 结构修复、OCR、图片分类/转写、资源引用和交付校验规范。它不是知识语义去重规范，也不授权知识蒸馏、跨书语义比较或外部模型处理。

正确的阶段边界：

1. 内容转换：原始来源 → 格式化 Markdown / 资源 / 处理报告；
2. 来源定位：Source / SourceVersion / AnchorMap / RawFragment；
3. 知识工程：SourceClaim / Case / Evidence / NormalizedKnowledgeAtom；
4. 语义治理：G0–G8、RelationAssertion、CanonicalKnowledge、KnowledgeDelta；
5. 消费与能力：检索、上下文、Skill / Workflow / Agent。

R3.1 规则中的批处理路径写作 temp/，VizTell 当前书稿目录为 temp-books/。应通过仓库级配置/适配合同处理，不直接改变通用规范的语义。

document-to-markdown-workflow main 中 R3.1 文件存在；prompts/README.md 尚未把它清晰登记为统一规范入口。旧版 705 行完整版提示词当前缺失，但 preview/book_export.py 和 tests/test_repository_layout.py 仍引用该路径。R3.1 不能冒充旧版完整版。

## 6. temp-books 只读边界与当前状态

本轮只读取 temp-books/_reports/processing-status.md，没有读取任何书稿正文或图片，没有执行批量处理。

当前报告口径：

- 70 份书稿 Markdown；
- 多轮增量结构修复已经发生；
- 最新记录包含 Prompting Generative AI、MASTER CLAUDE CODE、Untangling AI 等书稿的局部修复；
- 全库完整 R3.1 最终验收仍为 0/70。

0/70 表示尚未完成全库逐本正文、图片视觉分类/OCR、表格/列表渲染和最终终检，不代表 70 本全部格式错误。27 号报告中的五本 Validation Sample Manifest 仍是候选清单，不等于内容访问授权。

## 7. CI / PR / 测试证据矩阵

| 项目 | 当前证据 | 可得结论 |
|---|---|---|
| VizTell main | 最新 commit 未取得可核验 workflow run/status | CI 状态未知，不写通过 |
| document-to-markdown-workflow main | 最新 commit 未取得可核验 workflow run/status | CI 状态未知，不写通过 |
| ai-life-system main | Repository contract validation 失败 | 契约检查失败；非语义 Benchmark |
| shopable-station main | 最新 commit 未取得可核验 workflow run/status | 图片测试文件存在，但执行结果未知 |
| Ebook Library PR #1 | 无可核验 PR workflow run/status | PR 未通过 CI 证明 |
| R3 Demo | verify_demo.py 当前 17/22 | 5 项证据回查阻断；非语义正确率 |

## 8. 差异、未知与风险登记

| ID | 类型 | 发现 | 影响 | 当前处理 |
|---|---|---|---|---|
| A0-01 | 状态差异 | 25 中历史设计自评 95.1；27 最新复核为 92.85 | 不同评审口径不可混用 | 以 27 最新审计作为 R2.1 当前状态；本轮另用 28 固定权重 |
| A0-02 | 资产缺失 | 705 行旧版完整版提示词缺失但仍有调用点 | 转换工作流可能存在缺失依赖 | 交由 Workflow Owner 后续处理 |
| A0-03 | 导航缺失 | prompts/README 未清晰登记 R3.1 唯一入口 | 操作人员可能选择错误版本 | 记录为 Workflow 文档修订项 |
| A0-04 | Schema 缺口 | README 11 项与当前 8 个 Schema 不一致 | 领域对象与机器合同不完整 | 先做语义收敛，不直接补文件 |
| A0-05 | 语义边界 | Case、SourceFamily、EvidenceIndependenceGroup 与现有字段存在身份歧义 | 可能误合并、误计证据 | 保留 25 的概念裁决，后续修复 Schema |
| A0-06 | 权限风险 | ai-life Manifest 存在外部 AI 上传和公开发布限制 | 不可默认进入模型或公开输出 | 按 Rights / Access Policy 阻断 |
| A0-07 | 运行证据缺失 | 三仓没有可核验最新 CI，ai-life 契约校验失败 | 无法宣告系统测试通过 | 分离测试计划与执行结果 |
| A0-08 | 数据边界 | temp-books 完整 R3.1 仍 0/70；Manifest 未授权 | 不得开始批量语义处理 | 保持 V0 / metadata-only |
| A0-09 | 路径适配 | R3.1 的 temp/ 与实际 temp-books/ 不一致 | 批处理工具可能处理错目录 | 使用显式配置映射 |
| A0-10 | 产品假设 | 当前没有真实用户访谈、团队使用数据或生产 SLA 证据 | 产品优先级和规模需求尚未实证 | 在 A1/A2 标记假设，不冒充用户研究 |

## 9. A0 Gate 结论

**A0 基线恢复：通过（限定范围）。**

通过范围：权威资料、四仓 main 快照、PR 状态、代表性实现、Schema 目录、CI 可见证据、R3.1 与 temp-books 处理报告。

不代表：全仓代码审计完成、PR 已通过、R2.1 已解锁、语义 Benchmark 通过、真实用户需求已访谈、任何书稿已获批读取。

后续阶段必须继承本报告的事实/未知/阻断区分；新证据出现时增量更新，不覆盖历史审计记录。

## 10. 证据入口

- [VizTell 00 总览](./00_总览与核心框架.md)
- [R2 Owner 基线](./25_跨仓库知识资产权威与协作治理_R2.md)
- [R2.1 执行任务书](./26_R2.1历史恢复与受控验证执行任务书.md)
- [R2.1 最新审计](./27_R2.1执行审计报告与受控试点Manifest.md)
- [BMAD R1 任务书](./28_BMAD系统需求发现与总体架构重梳理任务书_R1.md)
- [R3.1 规范（Workflow 仓库）](https://github.com/shopable-ai/document-to-markdown-workflow/blob/main/prompts/ebook-md-%E7%94%B5%E5%AD%90%E4%B9%A6%E7%BB%9F%E4%B8%80%E8%A7%84%E8%8C%83-R3.1.md)
- [Ebook Library PR #1](https://github.com/shopable-ai/document-to-markdown-workflow/pull/1)
