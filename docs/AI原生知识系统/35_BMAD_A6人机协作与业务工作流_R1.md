# BMAD R1 · A6 人机协作与业务工作流

**状态**：UX/Workflow 设计稿；没有完成可用性测试或界面实现  
**原则**：不同工作任务采用不同工作台，不强行统一成一个全能知识 UI。

## 1. 角色与工作界面

| 工作界面 | 主要用户 | 主要任务 | 权威 Owner |
|---|---|---|---|
| 来源与书库管理 | 策展者/资源管理员 | 来源身份、版本、重复、许可、Asset | Ebook Library 目标模块 |
| 内容转换任务 | Workflow 操作者 | 提交转换、检查 OCR/图片/结构、验收 Artifact | document-to-markdown-workflow |
| 知识候选审核 | 语义审核者 | 查看 Claim/Case/Evidence、判断关系和增量 | VizTell |
| Canonical 浏览与回源 | 研究者/知识工作者 | 浏览知识、查看证据、比较条件、回到原文 | VizTell 数据；Station 可提供展示 |
| 领域知识与能力 | 领域 Owner | DomainMapping、Skill/Workflow 依赖和测试 | ai-life-system/实际能力 Owner |
| 权限与审计 | 合规/系统 Owner | Rights、Access Policy、撤回、审计和恢复 | 对应来源/对象 Owner |

## 2. 用户旅程与系统业务工作流

### WF-01 来源登记与准入

1. 用户选择/提交来源；
2. 系统解析已有 Work/Edition/SourceItem/Asset 引用；
3. 检查来源是否已登记、版本是否重复；
4. 显示许可、用途限制和访问范围；
5. 对 unknown/denied 的高风险操作阻断；
6. 用户确认处理范围和目的；
7. 创建来源处理任务。

人工关口：来源身份冲突、版权未知、外部模型处理、商业用途和共享权限。

### WF-02 内容转换与 Artifact 验收

1. 选择已授权来源和转换模式；
2. 运行 R3.1 内容格式修复/图片 OCR/资源检查；
3. 生成 Artifact、ProcessingRun、结构和锚点映射；
4. 检查原文保真、图片路径、OCR 疑点、表格和列表；
5. 标记 passed / needs_review / failed；
6. 通过后登记 ArtifactRef 和 SourceVersion 锚点映射。

人工关口：无法确认的 OCR、缺失图片、正文可能被误删、版权或来源范围变化。

禁止：将 R3.1 格式通过自动升级为语义抽取通过。

### WF-03 知识候选提取

1. 用户指定目标来源版本和内容范围；
2. 系统提取 RawFragment；
3. 识别作者主张、事实/定义、方法、案例、反例和 AI 推断；
4. 每条候选携带 Anchor、版本、提取方法和不确定性；
5. 进入候选审核队列；
6. 审核者接受、拒绝、拆分或要求补证。

人工关口：高风险主张、因果推断、数据数字、来源冲突、反例和无法回查的内容。

### WF-04 跨来源关系裁决

1. 对候选进行文件/文本/关键词/结构/语义召回；
2. 展示候选对及各自命题、条件、范围、时间、机制和证据；
3. 系统展示可能的 SourceFamily 和 EvidenceIndependenceGroup 线索；
4. 审核者选择等价、别名、同机制、细化、增加条件/边界、支持、反驳、冲突、部分重叠或 Unknown；
5. 记录裁决依据、规则版本和审核者；
6. 通过 Gate 的变更进入 ChangeSet；
7. 发布后生成新版本和影响报告。

默认动作不是“合并”。不确定时保留候选；禁止按相似度排序自动覆盖 Canonical。

### WF-05 Canonical 发布与更新

1. 汇总待发布 ChangeSet；
2. 检查对象身份、来源版本、锚点、权利、关系、证据和依赖；
3. 显示新增、变化、撤回和影响对象；
4. 人工批准；
5. 构建 Human View / Machine View / Search projection；
6. 原子切换 Release；
7. 失败则恢复旧 Release。

### WF-06 任务检索与上下文交付

1. 用户提交具体问题、任务、约束和所需结果；
2. 先检查用户身份和访问权限；
3. 精确/全文/结构检索，必要时扩大到语义候选；
4. 获取相关 Canonical、条件、案例、独立证据、反例和冲突；
5. 回查必要原文；
6. 组装最小充分上下文；
7. 显示引用、未知、冲突和时间状态；
8. 用户或 AI 完成任务并记录结果。

用户必须能看到：为什么这些知识被选中、哪些重要资料未命中、引用来自哪个版本、哪些判断仍不确定。

### WF-07 Skill / Workflow 晋级

1. 从重复任务中识别能力候选；
2. 证明任务频率、稳定性和用户价值；
3. 定义输入、输出、前置条件、权限、步骤、分支和失败；
4. 绑定 KnowledgeRef/Schema/Tool 依赖版本；
5. 建立独立测试集；
6. 实现并执行测试；
7. 能力 Owner 发布；
8. 知识或工具依赖变化时触发重新评估。

Agent 不是默认出口。只有稳定 Workflow 无法覆盖的开放动态决策才评估 Agent。

### WF-08 权利变化与撤回

1. Rights Owner 变更许可/访问状态；
2. 系统列出受影响 Source/Artifact/Knowledge/Index/Cache/Skill；
3. 阻断新读取、检索、外部处理和发布；
4. 失效下游投影；
5. 保留合规要求的最小审计记录；
6. 按 Owner 决定恢复、限制或删除；
7. 记录完成状态和未完成传播项。

### WF-09 反馈与复核

1. 用户提交纠错、反例、任务失败或新证据；
2. 原始反馈归属 TaskRun；
3. 系统生成复核候选；
4. 审核者判断反馈是否改变 Claim/Evidence/Relation/Canonical；
5. 需要时生成新 ChangeSet；
6. 不自动将满意度、点击或用户意见升级为事实。

## 3. 知识审核工作台的最小信息结构

每个候选审核项至少展示：

- 候选内容和类型；
- 原文片段、SourceVersion、Anchor；
- 作者陈述 / AI 推断 / 外部核验标识；
- 主题、命题、条件、范围、时间和否定；
- 相关 Canonical 和候选关系；
- 支持证据、反例、冲突和 Unknown；
- SourceFamily 线索；
- EvidenceIndependenceGroup 线索；
- 规则/模型/Prompt 版本；
- 权限状态；
- 变更影响和下游依赖。

审核状态/动作：accept、reject、split、defer、needs_review；Unknown 字段状态按 14 号第 16 节区分 unknown、not_evaluated、not_applicable。

候选关系分类按 17 号 G5：exact_duplicate、textual_variant、paraphrase_equivalent、alias_of、same_mechanism、contains、is_contained_by、refines、supplements、adds_condition、adds_boundary、adds_scope、adds_mechanism、adds_method_step、adds_evidence、adds_independent_evidence、adds_case、adds_counterexample、supports、weakens、refutes、updates、supersedes、replaces、obsolete_because_of、conflicts_with、depends_on、unrelated、uncertain_pending_review。

正式 RelationAssertion 的关系类型必须遵循 14 号第 15 节：Concept（alias_of、broader_than、narrower_than、related_to、overlaps_with）、Proposition/Mechanism（equivalent_to、paraphrase_of、contains、refines、adds_condition、adds_boundary、adds_scope、adds_mechanism、supports、weakens、conflicts_with、counterexample_to）、Provenance/Version（derived_from、quoted_from、revision_of、alternate_representation_of、has_primary_source、supersedes）、Capability（prerequisite_of、depends_on、complements、substitutes_for、implemented_by）。same_mechanism 只表达机制关联，不授权 Canonical 身份合并。

动作名称必须与对象关系 Schema 对齐；本清单是 UX 候选，不替代 14/16/17 的正式枚举。

## 4. 审核队列优先级

建议以错误影响而非相似度单值排序：

1. 权限/版权风险；
2. 可能导致 Canonical 错误合并或事实升级的高影响项；
3. 影响多个下游 Skill/Workflow 的关系变化；
4. 来源/锚点失效；
5. 高价值独立证据、反例和冲突；
6. 普通重复候选；
7. 低风险格式和元数据候选。

低置信、高风险项目必须人工审查；高相似度但低风险的项目也不能自动合并。

## 5. 异常与恢复交互

| 异常 | 系统反馈 | 用户动作 | 状态 |
|---|---|---|---|
| Rights unknown/denied | 显示限制和阻断原因 | 补充许可或停止 | blocked |
| SourceVersion 缺失 | 无法建立稳定锚点 | 补充来源版本 | needs_review |
| OCR 不清 | 显示原图和不确定区域 | 人工核对/保留原图 | needs_review |
| 候选关系证据不足 | 显示两侧来源和差异 | defer/unknown | candidate |
| 真实冲突 | 并列展示条件和证据 | contested/追加研究 | contested |
| Anchor 失效 | 显示旧版本与新版本映射 | 重新定位/保持失效 | invalidated |
| 发布失败 | 不激活部分 Release | 查看错误/回滚 | failed |
| Skill 依赖过期 | 阻止无提示继续发布 | 重新测试 | needs_review |

## 6. UX 设计约束

- 不把所有元数据默认铺满主界面；按任务渐进披露。
- 证据、原文和差异必须比模型置信度更容易查看。
- “Unknown / Insufficient Evidence”必须是正常操作，不是错误提示。
- 每个破坏性动作前显示影响范围并提供撤销/回滚。
- Human View 和 Machine View 来源于同一权威对象。
- 不同仓库的职责不同，不要求统一 UI 或统一导航。
- UI 预览只能验证布局和交互，不代表语义工作流正确。

## 7. A6 Gate 结论

本文件定义了角色、工作界面、九条工作流、审核字段和异常恢复。尚未完成用户可用性测试、界面原型验证和真实审核者试用。

**A6 设计产出完成；UX 验证 Gate 未通过。** 进入界面实现前，应先确认 P0 工作流和审核信息的最小集合。
