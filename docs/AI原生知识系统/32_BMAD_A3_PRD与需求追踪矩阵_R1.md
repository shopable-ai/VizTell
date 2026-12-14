# BMAD R1 · A3 PRD 与需求追踪矩阵

**状态**：PRD 研究稿；待 Product Brief 的用户与 MVP 假设确认  
**事实源**：00、15、19、20、21、22、25、27、29、30、31  
**原则**：需求先于技术；所有需求必须能追溯到用户任务、Owner、对象和验收。

## 1. 产品边界

本 PRD 描述跨来源知识资产系统的系统级需求，不重新定义：

- 书目身份和 Asset 权威：由 Ebook Library 目标应用承担，当前仍处于 Draft PR；
- R3.1 内容转换：由 document-to-markdown-workflow 承担；
- 通用知识身份、Canonical、证据和关系：由 VizTell 承担；
- 领域知识和领域能力：由 ai-life-system 等实际领域 Owner 承担；
- Markdown 阅读和展示：由 shopable-station 承担。

R3.1 完成不等于知识语义处理完成；知识候选不等于 Canonical；Canonical 不等于事实已证实；Skill/Workflow/Agent 不等于知识对象。

## 2. 功能需求

优先级：
- P0：受控端到端验证必须具备；
- P1：P0 通过后补足生命周期和能力化；
- P2：真实规模或多人需求出现后再评估。

| ID | 需求 | 用户/触发 | 输入与主要行为 | 输出 | Owner | 验收标准 | 优先级 |
|---|---|---|---|---|---|---|---|
| FR-01 | 来源引用登记 | 策展者收到新资料 | 接收 WorkRef/EditionRef/AssetRef 或显式外部来源引用；缺少 Ebook Library 时只登记临时引用，不创建第二套书目权威 | Source intake record | Ebook Library / VizTell 适配 | 每个来源可识别 Owner、来源 ID、版本/状态；无权威时显式标记 | P0 |
| FR-02 | 权利与访问准入 | 来源准备读取、OCR、外部处理或共享 | 分别检查 read、OCR、external AI、team share、public、commercial、redistribution 权限；unknown 默认阻断高风险操作 | Rights decision / access log | 来源资产 Owner；消费端执行 | 未授权操作 100% 阻断并记录；派生产物不扩大权利 | P0 |
| FR-03 | Artifact 接入 | 转换 Workflow 完成 | 接收 ArtifactRef、内容哈希、格式、处理运行和质量报告；不复制 Artifact 身份 | Artifact link | document-to-markdown-workflow 生产，Ebook Library 登记 | 引用可回查生成运行、版本、哈希；重复导入幂等 | P0 |
| FR-04 | 稳定锚点映射 | Artifact 可用于分析 | 按标题、Block、段落、页码/区域等建立 AnchorMap；行号仅为辅助 | SourceVersion + AnchorRef | Workflow 生产；VizTell 消费 | 重要片段有稳定版本与锚点；锚点失效显式标记 | P0 |
| FR-05 | RawFragment / SourceClaim 提取 | 研究者选择已授权范围 | 提取原文片段和作者主张；保留否定、量词、条件、范围、时间和原文跨度 | RawFragment / SourceClaim candidates | VizTell | 每条候选可回到 SourceVersion/Anchor；未知和拒判可保存 | P0 |
| FR-06 | 知识类型候选提取 | 需要形成可比较知识 | 分离 Concept、Fact、Claim、Principle、Mechanism、Method、Case、Counterexample、AI inference | Typed candidates | VizTell | 作者原话、AI 推断、外部核验不混淆；Case 不作为 knowledge_type 的简单替代 | P0 |
| FR-07 | Case / Evidence 分离 | 需要判断论证支持 | Case 保存场景和结果；Evidence 对特定 Claim 记录 supports/weakens/refutes/uncertain | Case / Evidence refs | VizTell | 案例不自动算证据；证据指向具体 Claim 和来源 | P0 |
| FR-08 | 多阶段候选召回 | 新候选进入库 | 先文件/版本/文本，再关键词/结构，必要时语义召回；输出候选对/候选簇 | Candidate set | VizTell | 召回分数只作为排序信号；不执行自动合并/删除 | P0 |
| FR-09 | 关系人工裁决 | 候选进入审核队列 | 展示命题、条件、范围、来源、反例和冲突；候选阶段按 17 号 G5 关系宇宙分类，正式 RelationAssertion 按 14 号第 15 节区分 Concept、Proposition/Mechanism、Provenance/Version、Capability 四类关系。unknown、not_evaluated、not_applicable 属于状态/字段语义，不是关系类型 | Versioned RelationAssertion / ReviewDecision | VizTell | 每条确认关系有证据、裁决者/方式、规则版本和状态；拒判保持候选 | P0 |
| FR-10 | SourceFamily / EvidenceIndependenceGroup | 多来源支持同一 Claim | 分别判断共同起源谱系与对目标 Claim 的证据独立性 | 两种独立分组引用 | VizTell | 转载数不等于独立证据数；翻译不自动增加独立性 | P0 |
| FR-11 | Canonical 生命周期 | 关系裁决达到发布条件 | 管理创建、修订、合并、拆分、撤回、恢复、过时状态和历史 ID | Canonical revision / ChangeSet | VizTell | 不复用 ID；错误合并可恢复；来源变化不静默删除 Canonical | P1 |
| FR-12 | KnowledgeDelta | 新资料带来变化 | 分别记录新措辞、案例、条件、边界、机制、方法、独立证据、反例、冲突和决策变化 | Delta record | VizTell | 案例增量、命题增量、证据增量分开统计 | P1 |
| FR-13 | 任务级上下文组装 | 用户提出具体问题 | 先权限过滤，再检索相关 Canonical、条件、案例、独立证据、反例和原文锚点 | Minimal Sufficient Context Pack | VizTell / 消费端 | 结果携带来源版本、状态、引用和 Unknown；未命中不等于不存在 | P0 |
| FR-14 | 人工审核队列 | 高风险或不确定候选产生 | 按风险、影响、依赖和置信度分级；支持 accept/reject/defer/needs_review | Review task / audit trail | VizTell | 高风险裁决必须人工确认；拒判和待处理不丢失 | P0 |
| FR-15 | Skill / Workflow 依赖注册 | 稳定重复任务出现 | 记录能力 Owner、输入输出、权限、失败、测试、依赖 KnowledgeRef 版本 | SkillRef / WorkflowRef | 实际能力维护仓库 | 未通过能力路由和任务测试不得发布；不按书籍自动生成 | P1 |
| FR-16 | 权利/版本影响传播 | 来源更新或 Rights 改变 | 定位 Artifact、Anchor、Evidence、Canonical、索引、缓存、Skill 的依赖影响 | Impact report / invalidation events | 各对象 Owner 协作 | 下游投影不能静默继续使用失效数据 | P1 |
| FR-17 | 运行审计与成本账本 | 每次处理/审核/查询 | 记录输入、来源范围、模型/规则版本、调用、Token、时间、人工耗时、错误和输出 | ProcessingRun / Cost ledger | 执行仓库；跨仓库引用 | 可回答看了什么、做了什么、花费多少、未处理什么 | P0 |
| FR-18 | 故障恢复与发布回滚 | 处理或发布失败 | 保持旧 Release 有效；失败批次不部分激活；恢复关系、引用和下游投影 | Rollback record | 对象 Owner | 失败可检测、可恢复、可审计；ID 不复用 | P1 |

## 3. 非功能需求

| ID | 类别 | 要求 | 验收原则 |
|---|---|---|---|
| NFR-01 | 可追溯性 | 每个正式知识对象保留来源、版本、锚点和裁决谱系 | 关键字段缺失不得静默发布 |
| NFR-02 | 权限 | Rights / Access Policy 在读取、外部处理、检索和展示前执行 | 未授权内容不进入模型上下文或下游投影 |
| NFR-03 | 数据完整性 | 原始来源只读；派生产物版本化；ID 不复用 | 哈希、版本和引用一致 |
| NFR-04 | 幂等性 | 重复提交同一来源/Artifact/任务不会产生重复权威对象 | 重放测试结果一致 |
| NFR-05 | 可恢复性 | 处理、发布、合并、拆分和撤回可恢复 | 关键失败场景有回归用例 |
| NFR-06 | 可观测性 | 每个 Run 记录状态、错误、成本和人工审核 | 可按 Run/来源/对象查询 |
| NFR-07 | 语义安全 | 不以相似度、聚类或 LLM 自评直接合并 | 自动合并为禁止项 |
| NFR-08 | 多语言 | 原版、正式译本和 AI 翻译分别保留身份和定位 | 翻译不被当作独立证据 |
| NFR-09 | 多模态 | 图片、表格、流程图、视频等保留原始资源和专属锚点 | OCR 不得替代空间关系和视觉信息 |
| NFR-10 | 性能与成本 | 记录解析、OCR、模型调用、检索、Token、存储和审核成本 | 阈值由真实基线测量后设定 |
| NFR-11 | 安全 | 外部资料作为不可信数据；提示注入不得直接获得工具权限 | 恶意指令隔离测试通过 |
| NFR-12 | 互操作 | 跨仓库只传稳定引用、版本和访问策略，不复制权威全文 | 未知 Schema 版本安全拒绝/降级 |

## 4. MVP 验收故事

### US-01 来源进入

作为策展者，我提交一个已获准处理的来源引用。系统显示来源身份、版本、许可状态和允许操作；Rights 为 unknown 时不能进入 OCR 或外部模型步骤。

### US-02 原文回查

作为审核者，我打开一条 Claim 候选，必须看到其原文片段、SourceVersion、Anchor、作者/AI 来源类型和处理版本。锚点无效时不得伪装成可验证。

### US-03 关系拒判

作为审核者，我看到两个高相似候选但条件不同。系统允许标记 adds_condition / related_to / unknown，不要求二选一合并。

### US-04 证据独立性

作为审核者，我看到多个来源引用同一上游研究。系统把共同起源与独立证据分开，不能将转载数量显示成独立证据数。

### US-05 任务检索

作为研究者，我提出一个问题。系统先执行权限过滤，再给出最小充分知识、条件、证据、反例、来源引用和 Unknown。

### US-06 撤回与恢复

作为 Owner，我撤回一个来源或撤销一条关系。系统显示受影响对象和下游投影，并可恢复到先前有效 Release。

## 5. 需求追踪矩阵

| FR | JTBD | 主要 P-L1 | 既有 Capability | 权威 Owner | 验收资产 |
|---|---|---|---|---|---|
| 01–02 | JTBD-01 | 03、09、15 | A01、B03、M03 | Ebook Library / 来源 Owner | Rights tests |
| 03–04 | JTBD-02 | 03、10、11 | A02、B01、B02 | Workflow / VizTell | Artifact/Anchor tests |
| 05–07 | JTBD-03 | 07、08、09、11 | C01、E01、E03、E04 | VizTell | Extraction gold set |
| 08–10 | JTBD-04/05 | 05、06、08、09 | C02、D01、D02、E02 | VizTell | Relation/independence benchmark |
| 11–12 | JTBD-06 | 06、08、10、17 | B02、K01、K02、D03 | VizTell | Lifecycle/Delta tests |
| 13 | JTBD-07 | 11、14、15 | I01–I04 | VizTell / consumer | Retrieval task set |
| 14 | JTBD-03/04 | 08、09、15 | M01–M03 | VizTell | Review workflow tests |
| 15 | JTBD-08 | 14、15、17 | J01–J04、I04 | Actual capability Owner | Skill/Workflow tests |
| 16–18 | JTBD-06/09/10 | 09、10、16、17 | B03、K02、L01–L03 | Corresponding Owner | Rights/rollback/ops tests |

## 6. 明确不属于本轮 PRD 冻结的事项

- 向量数据库、图数据库、RAG 框架和具体 Embedding/Reranker；
- 多租户 SaaS、计费、商业分发；
- 全自动语义合并；
- 全库自动 OCR / 蒸馏；
- 固定图片数量/Markdown 字数拆分阈值；
- 统一超级 Agent；
- 未经批准读取 temp-books；
- Ebook Library PR #1 合并。

## 7. PRD Gate

PRD 具备功能/非功能需求、角色、输入输出、Owner、依赖和验收映射；但以下仍需产品 Owner 确认：

1. 首个真实任务和主要用户；
2. 初始运行模式是单人还是小团队；
3. 首批真实样本的权利和读取范围；
4. 是否接受先文件化受控试点，再根据证据评估事务数据库。

因此本文件为可评审 PRD，不是已批准的产品范围冻结，也不授权业务开发。
