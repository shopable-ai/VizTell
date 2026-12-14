# BMAD R1 · A4 领域模型与 Owner 实施矩阵

**状态**：领域边界与对象映射建议；25 号 R2 仍是唯一跨仓库 Owner 权威基线  
**目标**：明确对象身份、限界上下文、生命周期和当前实现差距，不建立第二套 CanonicalKnowledge。

## 1. 限界上下文

| Bounded Context | 负责问题 | 权威仓库/模块 | 当前状态 |
|---|---|---|---|
| Bibliographic & Asset Catalog | 作品、版次、来源条目、文件资产、书目元数据和许可登记 | document-to-markdown-workflow 内的 Ebook Library 应用 | 目标 Owner 已设计；PR #1 Draft，main 未实现 |
| Content Transformation | 文件解析、Markdown 修复、OCR、图片处理、结构和转换运行 | document-to-markdown-workflow | 工具链和 R3.1 规范存在；完整 Artifact 登记闭环待验证 |
| Epistemic Source & Knowledge Governance | Source/SourceVersion、原始片段、Claim、Canonical、Case、Evidence、关系、增量 | VizTell | 架构定义较完整；Schema/运行链不完整 |
| Domain Knowledge & Capability | 领域映射、领域知识包、领域 Skill/Workflow/Agent | ai-life-system 或实际领域 Owner 仓库 | 有本地 Library/Skill；候选关系未完成语义审查 |
| Reader & Presentation | 阅读、目录、Markdown 渲染、图片加载和 Human View | shopable-station | 渲染实现存在；具体电子书入口接入待验 |
| Task Execution & Feedback | 任务执行、OutcomeObservation、原始 Feedback | 实际接收任务的业务系统 | 由任务发生处拥有，不在 VizTell 复制原始执行数据 |

四个实际 Git 仓库与一个尚在 Draft PR 的应用模块必须分开表述；不能把 Ebook Library 写成第五个独立仓库或已上线服务。

## 2. 对象层级与唯一 Owner

以下矩阵继承 25 号 R2，不构成 Owner 变更。

| 对象 | 语义职责 | 唯一权威 Owner | 其他仓库允许职责 | 生命周期重点 |
|---|---|---|---|---|
| Work | 逻辑作品身份 | Ebook Library 应用 | 引用 | 创建、合并/拆分书目身份、沿革 |
| Edition | 具体语言/版次/出版版本 | Ebook Library 应用 | 引用 | 版本登记、译本/版次关联 |
| SourceItem | 供应方目录记录/获取入口 | Ebook Library 应用 | 引用 | 供应方状态、来源映射 |
| Asset | 原始文件字节和 SHA-256 | Ebook Library 应用 | 读取授权文件 | 导入、校验、保留、撤回 |
| Artifact identity / derivation | 派生产物身份与来源关系 | Ebook Library 应用 | Workflow 生成内容 | 派生版本、翻译关系 |
| Artifact generation / ProcessingRun | 转换运行和质量验收 | document-to-markdown-workflow | 提供 ArtifactRef | 重跑、失败、产物版本 |
| SourceStructure / AnchorMap | 结构和来源锚点 | document-to-markdown-workflow | VizTell 消费 | 锚点版本、失效映射 |
| MetadataEvidence | 书目字段的来源证据 | Ebook Library 应用 | 引用 | 字段原值/规范值/证据来源 |
| RightsProfile / LicenseAssertion | 来源许可与使用权限 | 来源资产 Owner | 所有消费端执行 | 允许用途、限制、撤回 |
| Source / SourceVersion | 认识论来源身份与不可变版本 | VizTell | 引用 WorkRef/EditionRef/ArtifactRef | 版本、状态、锚点绑定 |
| SourceFamily | 共同来源/转述起源谱系 | VizTell | 提供来源线索 | 谱系变更和裁决 |
| RawFragment / SourceClaim | 原文片段和来源主张 | VizTell | 上游提供原文定位 | 来源版本、Anchor、状态 |
| NormalizedKnowledgeAtom | 归一化知识候选 | VizTell | 领域系统消费 | 候选、复核、拒绝 |
| CanonicalKnowledge | 稳定知识身份 | VizTell | 领域映射/投影 | 修订、合并、拆分、撤回、恢复 |
| Case / CaseVersion | 具体案例及版本 | VizTell（通用案例） | 领域专属案例可由领域 Owner 管理并链接 | 版本、场景、结果、角色 |
| Evidence | 对特定 Claim 的支持/反驳/限制证据 | VizTell | 保留原始来源资产 | 证据状态、独立性、撤回 |
| EvidenceIndependenceGroup | 对目标 Claim 的证据独立性 | VizTell | 提供来源谱系线索 | 目标 Claim 相关的独立性判断 |
| RelationAssertion | 类型化语义关系与裁决记录 | VizTell | 消费 | 版本、证据、裁决、撤销 |
| KnowledgeDelta | 知识新增/变化账本 | VizTell | 消费 | 新案例/条件/证据/冲突/决策变化 |
| DomainMapping | Canonical 到领域模型的映射 | ai-life-system / 对应领域 Owner | 引用 Canonical ID | 映射版本和失效 |
| Skill / Workflow / Agent | 实际任务能力资产 | 实际维护该能力的仓库 | 通过稳定依赖调用 | 版本、输入输出、测试、依赖 |
| TaskRun / OutcomeObservation | 任务执行和结果反馈 | 接收任务的业务系统 | 提交复核候选 | Run、结果、回写 |
| HumanView / MachineView / Search Index | 权威数据的消费投影 | 对应消费/展示组件 | 只读生成/缓存 | 可重建、可失效，不是新权威 |

## 3. 核心关系模型

~~~mermaid
flowchart TD
  Work[Work] --> Edition[Edition]
  Edition --> Asset[Asset]
  Asset --> Artifact[Artifact]
  Artifact --> SourceVersion[SourceVersion]
  SourceVersion --> AnchorMap[AnchorMap]
  AnchorMap --> Fragment[RawFragment]
  Fragment --> Claim[SourceClaim]
  Claim --> Atom[NormalizedKnowledgeAtom]
  Atom --> Canonical[CanonicalKnowledge]
  Claim --> Case[Case / CaseVersion]
  Claim --> Evidence[Evidence]
  SourceVersion --> Family[SourceFamily]
  Evidence --> Independence[EvidenceIndependenceGroup]
  Canonical --> Relation[RelationAssertion]
  Relation --> Delta[KnowledgeDelta]
  Canonical --> Domain[DomainMapping]
  Domain --> Skill[Skill / Workflow]
  Skill --> Task[TaskRun]
  Task --> Outcome[OutcomeObservation]
~~~

说明：

- Work/Edition 是书目身份；Source/SourceVersion 是认识论来源身份。
- Asset 的 SHA-256 是文件字节身份；不能代替 SourceVersion 或 CanonicalKnowledge。
- Artifact/Translation 是内容派生产物；不等于 KnowledgeAtom。
- RawFragment 和 SourceClaim 保留来源，不代表知识已被证实。
- CanonicalKnowledge 是稳定语义身份，不是事实真值认证。
- Case、Evidence 和 Counterexample 角色分离。
- SourceFamily 与 EvidenceIndependenceGroup 必须是不同对象；后者还必须针对目标 Claim 判断。
- RelationAssertion 是可版本化裁决；same_mechanism 不授权 Canonical 身份合并。
- Skill/Workflow/Agent 是能力对象，不是知识对象。

## 4. 关键语义边界

| 不可混淆项 | 正确边界 |
|---|---|
| Work vs Source | 书目作品身份 vs 认识论来源身份 |
| Edition vs SourceVersion | 出版/语言版次 vs 不可变内容版本 |
| Asset hash vs Canonical ID | 文件字节身份 vs 语义知识身份 |
| Artifact vs KnowledgeAtom | 转换/翻译产物 vs 语义候选 |
| RawFragment vs Claim | 原文跨度 vs 来源表达的主张 |
| Claim vs Fact | 来源陈述默认是 Claim；Fact 需要独立核验条件 |
| Case vs Evidence | 案例场景/行动/结果 vs 对特定主张的支持或反驳 |
| MetadataEvidence vs Evidence | 书目字段证据 vs 知识主张证据 |
| SourceFamily vs EvidenceIndependenceGroup | 共同起源谱系 vs 对特定主张的证据独立性 |
| CanonicalKnowledge vs Truth | 稳定身份不等于已证实为真 |
| Relation vs Identity | 相关/互补/同机制不等于身份等价 |
| Knowledge vs Capability | 知道什么 vs 能稳定完成什么任务 |
| Projection vs Authority | 展示/索引/缓存不能形成第二权威 |

## 5. 现有 Schema 与对象覆盖缺口

当前 schemas 目录有 8 个 JSON Schema，README 列出的 11 个中有 3 个缺失。主要差距：

1. SourceVersion 尚未作为独立不可变对象建模；
2. RawFragment 缺少独立 Schema；
3. Case/CaseVersion 缺少独立对象 Schema；
4. KnowledgeDelta 缺少事件化 Schema；
5. SourceFamily 与 EvidenceIndependenceGroup 缺少独立 Schema；
6. RightsProfile/LicenseAssertion 缺少完整的权利对象模型；
7. Skill/Workflow 依赖与 Implementation Routing 缺少统一机器合同；
8. Benchmark Case 与 Validation Manifest Schema 缺失。

现有 source.schema.json 中标量 version 不能替代 SourceVersion；Source/Evidence 中的自由字符串 independence_group 不能替代两个独立实体；knowledge_type 包含 case 不能替代 Case。

**本轮不新增 Schema。** 每个缺口必须先在 14/16/17 中明确语义、身份、Owner、生命周期、迁移策略和正反例，再进入 Schema 设计与回归。

## 6. Owner 与实现状态分离

| 能力/对象 | 设计状态 | 实现状态 | 测试/验证状态 |
|---|---|---|---|
| Work/Edition/Asset/Artifact identity | designed | Ebook Library PR #1 Draft | not validated |
| R3.1 内容转换 | documented/designed | Workflow 工具链存在 | 当前全库验收未通过 |
| Source/SourceVersion/Anchor | designed | 部分 Schema/文档 | 不完整 |
| RawFragment/Claim/Canonical | designed | 部分 Schema/候选资产 | 无独立语义 Benchmark |
| SourceFamily/EvidenceIndependenceGroup | documented/designed | 候选关系/字段不完整 | semantic_review not_run |
| Domain Mapping / Skill | designed/implemented in domain repository | 部分本地资产存在 | 关系候选待人工 |
| Markdown lazy image | implemented | Station renderer/client code | 测试文件存在，最新 CI 未核验 |
| Cross-repo contract | designed | 无完整运行 API/event 闭环证据 | not validated |

## 7. 生命周期状态建议

状态是各对象 Owner 的本地生命周期，不强制所有对象使用同一枚举。

- Source intake：proposed → rights_review → accepted / rejected → archived / withdrawn；
- Artifact：queued → processing → generated → validating → accepted / needs_review / failed → superseded；
- Knowledge candidate：extracted → normalized → candidate_review → accepted / rejected / deferred；
- RelationAssertion：proposed → adjudicating → confirmed / rejected / unknown → superseded / revoked；
- Canonical：draft → active → contested / unsupported / obsolete → withdrawn / restored；
- Skill/Workflow：candidate → specified → implemented → tested → published → deprecated / disabled。

任何状态变更必须由对应 Owner 记录版本、决策者/方式、时间、证据和影响范围。不能跨仓库直接改写他方权威对象。

## 8. A4 Gate 结论

领域边界和唯一 Owner 继承 25 号 R2；本文件补充当前实现差距和对象关系视图，不创建第二套权威。

**A4 领域研究完成；Schema Gate 未通过。** 缺少对象语义收敛、完整 Schema、兼容策略和正反例测试，因此当前不得开始生产 Schema 批量生成或数据库迁移。
