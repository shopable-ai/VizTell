# BMAD R1 · A8 MVP 路线图、Epic / Story 与阶段门

**状态**：实施规划稿；尚未获准进入业务代码开发  
**产品建议**：内部单维护者/小团队、受控来源、证据优先的端到端垂直切片

## 1. 实施路线总览

~~~mermaid
flowchart TD
  A0[A0 四仓基线恢复：完成] --> A1[A1 需求确认：待用户确认]
  A1 --> A2[A2 Product Brief / PRD 冻结]
  A2 --> A3[A4 对象语义与 Schema 收敛]
  A3 --> A4[V0 合成 Benchmark]
  A4 --> A5[V1 Manifest 与授权]
  A5 --> A6[受控端到端 MVP]
  A6 --> A7[独立 Benchmark 与真实任务]
  A7 --> A8[领域接入与规模评估]
~~~

| 阶段 | 目标 | 主要交付 | Gate | 当前状态 |
|---|---|---|---|---|
| P0 | Brownfield 基线恢复 | 29 号 A0 审计 | Gate 0 | limited pass |
| P1 | 需求与产品确认 | 30/31/32 | Gate 1/2 | 研究完成，待确认 |
| P2 | 领域/Schema/合同收敛 | 33/34 修订和 Schema 提案 | Gate 3 | 设计有缺口 |
| P3 | V0 合成验证 | 36 设计、合成集和回归结果 | Gate 4a | 未执行 |
| P4 | 受控样本授权 | Manifest、Rights、Data Usage Log | Gate 4b | 未授权 |
| P5 | 端到端 MVP | 来源→候选→人工裁决→检索 | Gate 5a | 未开始 |
| P6 | 独立语义 Benchmark | 200/12/20 与独立复核 | Gate 5b | 未开始 |
| P7 | 能力编译与领域接入 | 一个 Skill/Workflow 试点 | Gate 6 | 未开始 |
| P8 | 规模/产品化评估 | 成本、性能、团队需求和运营方案 | Product Gate | 未开始 |

## 2. Epic 列表

| Epic | 目标 | 依赖 | 完成定义 | 优先级 |
|---|---|---|---|---|
| E0 Baseline & Decision | 保留真实基线、状态和冲突 | 无 | 29 号报告和证据入口可回查 | Done（限定范围） |
| E1 Product Scope | 确认首要用户、首个任务、MVP 边界 | E0 | Product Brief/PRD 获 Owner 批准 | P0 |
| E2 Source & Rights Contract | 统一来源引用、权利和转换输入输出 | E1 | Rights Gate 和 ArtifactRef 合同通过 | P0 |
| E3 Domain & Schema | 收敛核心对象、Owner、生命周期和 JSON Schema | E1/E2 | Schema/README/反例/兼容策略一致 | P0 |
| E4 Synthetic Benchmark | 验证语义边界、拒判、独立性和增量 | E3 | 200/12/20 合成回归可重复运行 | P0 |
| E5 Controlled Manifest | 选择最小真实样本并获得授权 | E4 | 精确路径、哈希、权利、范围和批准齐全 | P0 |
| E6 Knowledge Review Pipeline | 候选提取、召回、人工裁决和发布 | E2/E3/E4 | 端到端审计链可复现 | P0 |
| E7 Task Retrieval | 任务级上下文、引用和 Unknown | E6 | 20 个任务中引用和条件可验收 | P1 |
| E8 Capability Promotion | 稳定任务转 Skill/Workflow | E7 | 一个能力有契约、依赖和独立测试 | P1 |
| E9 Lifecycle & Operations | 版本、撤回、回滚、成本、监控 | E6 | 故障演练和成本账本通过 | P1 |

## 3. 关键 User Stories

### E1 Product Scope

- US-E1-01：产品 Owner 确认首要用户和真实任务；验收：有明确任务输入、输出、发生频率、错误后果和成功指标。
- US-E1-02：产品 Owner 确认 MVP 非目标；验收：不包含多租户 SaaS、全库处理、自动合并和先行数据库选型。
- US-E1-03：把 FR 映射到 RP/P-L1/CAP/Owner；验收：没有新增重复问题分类或重复能力。

### E2 Source & Rights

- US-E2-01：登记来源引用；验收：稳定 Owner、ID、版本和状态可识别。
- US-E2-02：执行 Rights Gate；验收：unknown/denied 的外部处理和共享操作被阻断。
- US-E2-03：接入 ArtifactRef；验收：可回到 Workflow Run、内容哈希和验收报告。
- US-E2-04：接入 AnchorMap；验收：格式变化后仍能追踪版本和锚点。

### E3 Domain & Schema

- US-E3-01：为 SourceVersion 定义独立身份；验收：与 Edition/Artifact 不混淆。
- US-E3-02：为 RawFragment / SourceClaim 定义对象边界；验收：原文片段与作者主张可分开引用。
- US-E3-03：为 Case / CaseVersion 定义独立对象；验收：案例不由 knowledge_type=case 代替。
- US-E3-04：分离 SourceFamily 与 EvidenceIndependenceGroup；验收：同一来源故事和独立证据可分别表示。
- US-E3-05：定义 KnowledgeDelta；验收：案例、条件、边界、机制、证据和冲突增量分开。
- US-E3-06：对齐 Schema README 和实际 JSON Schema 文件；验收：无缺失引用、无第二套 Canonical。
- US-E3-07：定义 schema_version、兼容和弃用策略；验收：未知版本不会静默误读。

### E4 Synthetic Benchmark

- US-E4-01：建立关系类型金标用例；验收：覆盖等价、同机制、条件、边界、冲突、证据不足和反例。
- US-E4-02：建立多成员知识簇；验收：覆盖非传递相似、cannot-link 和全成员对检查。
- US-E4-03：建立伪多源/真独立证据用例；验收：SourceFamily 和 EIG 结果不同且可解释。
- US-E4-04：建立端到端任务用例；验收：20 个任务能检查引用、上下文、Unknown 和停止条件。
- US-E4-05：运行 Schema 与回归测试；验收：报告版本、分子分母、失败项和重现命令。

### E5 Controlled Manifest

- US-E5-01：选取 3–5 个代表样本；验收：每个样本说明为什么选、测试什么。
- US-E5-02：确认每个样本的权利；验收：read / OCR / semantic / external AI / share 等权限分开。
- US-E5-03：确认路径、哈希和允许范围；验收：未列入范围的资料不读取。
- US-E5-04：记录 Data Usage Log；验收：能回答本轮看了什么、做了什么、没有做什么。
- US-E5-05：用户批准后进入 V1；验收：无批准不得开始。

### E6 Knowledge Review Pipeline

- US-E6-01：提取候选并保留原文锚点；验收：无来源的正式候选不能发布。
- US-E6-02：召回候选关系；验收：只产生候选，不自动合并。
- US-E6-03：人工裁决关系；验收：有证据、规则版本、审核者和状态。
- US-E6-04：发布 ChangeSet；验收：权限、引用、关系和依赖检查通过。
- US-E6-05：失败回滚；验收：旧 Release 保持有效。

### E7 Task Retrieval / E8 Capability

- US-E7-01：按任务组装最小充分上下文；验收：引用正确、条件/反例不丢失。
- US-E7-02：展示 Unknown 和未命中风险；验收：不得把未召回解释为不存在。
- US-E8-01：识别一个重复稳定任务；验收：输入/输出/权限/失败/依赖可描述。
- US-E8-02：建立一个 Skill/Workflow；验收：独立测试通过，依赖版本明确。
- US-E8-03：依赖知识变化时触发复审；验收：不自动覆盖已发布能力。

## 4. 关键路径

~~~text
用户确认首个任务
→ Product Brief/PRD 冻结
→ 对象语义与 Schema
→ 合成 Benchmark
→ 受控 Manifest
→ 端到端知识审核链
→ 任务检索
→ 独立 Benchmark
→ Skill/Workflow 试点
~~~

关键路径上游未通过时，不得并行开发下游生产能力。可并行准备文档、反例和本地测试设计，但不能把并行准备写成实现完成。

## 5. 资源与风险控制

- 第一阶段按一个主维护者、有限审核者设计；真实并发数据出现前不增加多租户/微服务。
- 先用合成数据验证规则，真实书稿不作为默认上下文。
- 不做全库两两 LLM 比较；候选召回分层，昂贵语义判断仅用于有限候选。
- 高风险关系必须人工裁决；审核队列按风险而非单一相似度排序。
- 每个阶段设置 Stop Condition；成本超过用户价值时降低处理深度或停止。
- 不为达到进度数字而扩大范围或伪报通过。

## 6. A8 Gate 结论

MVP、Epic、Story、依赖和阶段门已形成。产品 Owner 仍需确认首要用户和首个真实任务；Schema、Benchmark 和 Manifest Gate 未通过。

**A8 规划产出完成；实施 Gate 未通过。当前不授权进入业务代码开发或真实书库处理。**
