# BMAD R1 · A5 总体架构与跨仓库契约

**状态**：目标架构建议稿；不是运行系统设计冻结  
**架构基线**：25 号 R2；能力路由：19/20；来源与知识生命周期：16/17/23/24

## 1. 架构原则

1. 先需求和对象边界，后技术选型。
2. 四仓是职责边界，不代表必须部署为四个微服务。
3. 每个权威对象只有一个 Owner；展示、索引、缓存和机器投影不形成第二权威。
4. 内容转换、知识治理、能力消费分层。
5. 所有跨仓库数据以稳定引用、版本和访问策略为主，不复制权威全文。
6. 语义相似只召回候选，不授权自动合并。
7. 权限过滤发生在内容进入模型上下文之前。
8. 发布必须有 ChangeSet、校验、原子切换和回滚路径。
9. Search/RAG/向量/图数据库/Agent 都是待评估实现选项，不是架构前提。

## 2. 三平面逻辑架构

### Plane A：Source & Transformation Plane

负责来源资产身份、权利、原始文件、转换、结构、图片、Artifact 和 AnchorMap。

- Ebook Library（当前仅 Draft PR 中的应用模块）：Work、Edition、SourceItem、Asset、MetadataEvidence、Artifact 身份和派生关系。
- document-to-markdown-workflow：R3.1 内容修复、OCR、图片处理、结构恢复、ProcessingRun、Artifact 生成与验收。
- 输出 Source/Artifact/Anchor 引用，不负责 CanonicalKnowledge 裁决。

### Plane B：Knowledge Governance Plane

由 VizTell 负责通用认识论来源、知识身份和治理：

- Source / SourceVersion / SourceFamily；
- RawFragment / SourceClaim；
- NormalizedKnowledgeAtom / CanonicalKnowledge；
- Case / CaseVersion / Evidence / EvidenceIndependenceGroup；
- RelationAssertion / KnowledgeDelta；
- ReviewDecision / ChangeSet / Release / Rollback。

本平面负责候选召回、语义裁决、证据独立性、增量和知识生命周期；不负责书目资产的第二份权威登记。

### Plane C：Consumption & Capability Plane

负责知识的消费视图、领域映射和任务执行：

- ai-life-system：领域模型、DomainMapping、领域知识包、领域 Skill/Workflow；
- shopable-station：Markdown 阅读、Human View、图片/媒体展示；
- 实际任务系统：执行 Skill/Workflow/Agent，记录 TaskRun 和 OutcomeObservation。

本平面消费稳定 KnowledgeRef；不自行维护通用 Canonical 身份。

### Cross-cutting Control Plane

跨三个平面提供控制，不建立第四份知识事实库：

- Identity / Access Policy / Rights；
- Schema 与 Object Version；
- Provenance / Audit / Idempotency；
- Review / Release / Rollback；
- Cost / Observability / Error Taxonomy；
- Prompt Injection Isolation；
- Dependency / Invalidation / Notification。

## 3. System Context

~~~mermaid
flowchart LR
  User[用户 / 研究者 / 策展者] --> Intake[来源登记与权限检查]
  Intake --> SourcePlane[来源与转换平面]
  SourcePlane --> KnowledgePlane[知识治理平面 VizTell]
  KnowledgePlane --> Review[人工审核与发布]
  Review --> Consume[领域与消费平面]
  Consume --> Task[查询 / Skill / Workflow / Agent]
  Task --> Feedback[任务结果与反馈]
  Feedback --> KnowledgePlane
  Rights[Rights / Access Policy] -.控制.-> SourcePlane
  Rights -.控制.-> KnowledgePlane
  Rights -.控制.-> Consume
  Audit[版本 / 审计 / 成本 / 回滚] -.横切.-> SourcePlane
  Audit -.横切.-> KnowledgePlane
  Audit -.横切.-> Consume
~~~

## 4. 核心数据流

### DF-01 来源登记与转换

用户/操作者 → Work/Edition/SourceItem/Asset 引用 → Rights Gate → R3.1 Workflow → Artifact/ProcessingReport/AnchorMap → VizTell SourceVersion 引用。

约束：
- R3.1 只负责内容保真、结构和资源处理；
- 原始文件只读；
- Artifact 身份与 Artifact 内容生成权分离；
- 权限 unknown 时不进入受限处理；
- 不通过文件名作为跨仓库外键。

### DF-02 知识提取与语义治理

SourceVersion/Anchor → RawFragment/SourceClaim → typed candidates → G0–G8 候选召回 → 人工/规则裁决 → Canonical/Case/Evidence/Relation/Delta → ChangeSet/Release。

约束：
- 作者主张、AI 推断、外部核验分开；
- Case 与 Evidence 分开；
- SourceFamily 与 EvidenceIndependenceGroup 分开；
- same_mechanism 不自动等价；
- 拒判和 Unknown 是一等状态。

### DF-03 任务级消费

任务/约束 → Access Policy 过滤 → 精确/全文/结构/语义候选召回 → Canonical 与关系 → 条件/证据/反例/Unknown → 原文 Anchor 回查 → Context Pack → 任务执行。

约束：
- 先权限后检索上下文；
- 不默认整书入上下文；
- 检索排序分数不等于正确性；
- 未命中不等于来源不存在。

### DF-04 反馈与生命周期

TaskRun/OutcomeObservation → 反馈分类 → 复核候选 → 影响分析 → Canonical/Relation/Skill 复审 → 新 Release 或保持原状态。

约束：
- 满意度、点击和任务成功不是自动事实证据；
- 反馈不直接修改 Canonical；
- Skill 依赖变化只触发评估，不自动覆盖 Skill。

### DF-05 权利撤回与恢复

Rights change / Source withdrawal → 依赖图定位 → 阻断后续读取/检索/发布 → 派生索引和缓存失效 → 审计保留最小必要 tombstone → 旧 Release 回滚或重新发布。

## 5. 跨仓库引用合同草案

通用 ObjectRef：

~~~yaml
object_ref:
  object_id: "stable-id"
  object_type: "SourceVersion"
  owner_repository: "shopable-ai/VizTell"
  schema_version: "1.0"
  object_version: "revision-or-content-version"
  status: "active"
  content_hash: "sha256:..."
  access_policy_ref: "..."
  provenance_ref: "..."
~~~

来源锚点扩展：

~~~yaml
source_anchor_ref:
  source_version_id: "..."
  anchor_id: "..."
  anchor_type: "heading|block|page_region|time_range|code_symbol"
  anchor_map_version: "..."
~~~

事件信封草案：

~~~yaml
event_envelope:
  event_id: "..."
  event_type: "artifact.validated"
  event_version: "1.0"
  occurred_at: "ISO-8601"
  producer_repository: "..."
  aggregate_ref: {}
  idempotency_key: "..."
  correlation_id: "..."
  payload_ref: "..."
  access_policy_ref: "..."
~~~

候选事件类型：

- source.registered；
- rights.changed；
- artifact.generated；
- artifact.validated；
- source-version.published；
- knowledge-candidate.created；
- relation.adjudicated；
- canonical.revised；
- knowledge-delta.published；
- dependency.invalidated；
- task.outcome.recorded；
- release.rolled-back。

这些是接口设计候选，不代表当前已存在 API、消息队列或事件总线。初始试点可以使用版本化文件和 Git commit 作为审计载体；只有在需要跨仓库异步通知、重试和高并发时再实现事件传输。

## 6. 技术方案比较

| 维度 | A 文件/Git 优先模块化流程 | B 关系型事务服务 | C 分布式服务 + 专用检索/图存储 |
|---|---|---|---|
| 初始复杂度 | 低 | 中 | 高 |
| 版本审计 | 强 | 需额外设计 | 需跨服务治理 |
| 单维护者批处理 | 合适 | 可行但可能过重 | 过度 |
| 多人并发 | 弱 | 强 | 强但复杂 |
| 复杂查询 | 有限 | 强 | 强 |
| 回滚 | Git/版本文件较直接 | 需事务/快照/变更集 | 跨服务复杂 |
| 运行成本 | 低 | 中 | 高 |
| 迁移成本 | 后续需规划 | 中 | 高 |
| 当前证据匹配 | 高 | 未证明必要 | 未证明必要 |

**推荐当前 MVP 采用 A 作为受控试点载体**：保留 Owner 仓库内版本化文档、Manifest、候选记录和审计报告；不把 Git 文件化视为永久规模化方案。若出现并发写入、复杂事务、权限查询或检索延迟的真实需求，重新评估 B。

### 检索与 AI 技术后置

- Full-text / exact / structured search：作为基线优先验证；
- Hybrid / Embedding：只有当真实查询基线召回不足时引入；
- RAG：是上下文组装方式，不是知识治理层；
- Knowledge Graph：先保证 Canonical ID + typed RelationAssertion，只有多跳关系查询有明确业务价值才评估图数据库；
- Skill/Workflow：先稳定任务契约和回归，再发布；
- Agent：只在不可预先枚举的动态分支确有必要时评估；
- Microservices：仓库 Owner 分离不等于部署微服务。

## 7. 架构决策记录

| ADR | 决策 | 当前状态 | 重评触发 |
|---|---|---|---|
| ADR-01 | 四仓职责分离，Ebook Library 是 Workflow 仓库内模块 | 继承 25 | PR 合并/Owner 变化 |
| ADR-02 | CanonicalKnowledge 唯一 Owner 为 VizTell | 继承 25 | 经正式治理决策变更 |
| ADR-03 | R3.1 内容转换与语义知识工程分层 | 接受 | 仅在职责合同变化时复核 |
| ADR-04 | 不自动语义合并 | 接受 | 不允许被技术选型取消 |
| ADR-05 | 初始文件/Git 优先受控试点 | 建议 | 并发/事务/查询证据 |
| ADR-06 | 向量/图/RAG 不作为前置架构 | 接受 | Benchmark 证明必要 |
| ADR-07 | Human View / Machine View 是同一权威数据的投影 | 继承 25 | 不能产生第二权威 |

## 8. 可观测与恢复

每个处理 Run 至少记录：
- run_id、输入引用和允许范围；
- producer repo、commit、schema/prompt/model/rule version；
- 输入/输出哈希；
- 处理阶段、状态、错误和重试；
- Token、模型调用、OCR/解析耗时、人工审核耗时；
- 产生/更新的对象引用；
- 未处理范围和停止原因。

发布采用：
准备 ChangeSet → 来源/权限/Schema/关系/引用校验 → 构建投影 → 原子切换 Release → 失败恢复旧 Release。

## 9. A5 Gate 结论

总体逻辑架构和合同草案已形成，但跨仓库 API/Event 尚未实现，技术栈、数据库和部署拓扑尚未冻结。

**A5 设计研究完成；运行架构 Gate 未通过。** 不得把本文件描述为已部署架构，也不得据此安装数据库或开始多服务开发。
