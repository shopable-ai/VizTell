# BMAD R1 · 综合评审、风险决策与下一阶段入口

**任务**：AI-NATIVE-KNOWLEDGE-ASSET-BMAD-DISCOVERY-R1  
**评审日期**：2026-12-14  
**Owner**：VizTell  
**状态**：BMAD R1 文档研究交付完成；需求/架构/验证 Gate 未全部通过

## 1. R1 交付索引

| 阶段 | 交付 | 当前结论 |
|---|---|---|
| A0 | [29 四仓事实基线与差异审计](./29_BMAD_A0四仓事实基线与差异审计_R1.md) | 限定范围通过 |
| A1 | [30 系统需求地图与 JTBD](./30_BMAD_A1系统需求地图与JTBD_R1.md) | 研究完成，待用户确认 |
| A2 | [31 Product Brief](./31_BMAD_A2_ProductBrief_R1.md) | 建议稿，未冻结 |
| A3 | [32 PRD 与需求追踪矩阵](./32_BMAD_A3_PRD与需求追踪矩阵_R1.md) | 需求稿，未冻结 |
| A4 | [33 领域模型与 Owner 实施矩阵](./33_BMAD_A4领域模型与Owner实施矩阵_R1.md) | 领域研究完成，Schema Gate 未通过 |
| A5 | [34 总体架构与跨仓库契约](./34_BMAD_A5总体架构与跨仓库契约_R1.md) | 目标架构建议，未实现 |
| A6 | [35 人机协作与业务工作流](./35_BMAD_A6人机协作与业务工作流_R1.md) | 工作流设计完成，UX 验证未执行 |
| A7 | [36 Benchmark/质量/安全/版权/Manifest](./36_BMAD_A7_Benchmark质量安全版权与ManifestGate_R1.md) | 验证设计完成，当前保持 V0 |
| A8 | [37 MVP 路线图、Epic/Story](./37_BMAD_A8_MVP路线图EpicStory与阶段门_R1.md) | 规划完成，实施未授权 |

本轮没有修改 25、26、27 历史权威文件；没有合并 PR；没有开发业务代码；没有修改数据库；没有批量读取或处理 temp-books；没有创建新生产 Schema。

## 2. 综合架构结论

推荐的系统逻辑是三个业务平面与一组横切控制：

1. Source & Transformation Plane：Ebook Library 目标应用 + document-to-markdown-workflow；
2. Knowledge Governance Plane：VizTell；
3. Consumption & Capability Plane：ai-life-system、shopable-station 和实际任务系统；
4. Cross-cutting Control：Rights、Access Policy、Schema/Object Version、Provenance、Audit、Review、Release、Rollback、Cost、Observability。

这是逻辑边界，不代表必须部署为三个或多个微服务。四个实际仓库保持各自唯一 Owner；Ebook Library 仍是 Workflow 仓库中的 Draft PR 模块。

## 3. 固定权重评分

严格沿用 28 号任务书权重，不调整权重，不用实现测试分数替代设计评分。

| 维度 | 权重 | R1 评分 | 评分依据 |
|---|---:|---:|---|
| 原始目标、用户问题与需求完整性 | 10% | 92 | 已形成问题树和端到端目标；缺正式用户访谈 |
| 用户角色、场景和 JTBD 覆盖 | 8% | 90 | 角色/场景/JTBD 已映射；缺真实使用频率和错误成本数据 |
| 产品范围、边界与 MVP | 8% | 93 | 推荐单维护者受控垂直切片；待 Owner 确认 |
| 领域划分与唯一 Owner | 10% | 96 | 25 基线明确；PR #1 尚未实现不改变目标 Owner |
| 对象身份、语义模型与 Schema 一致性 | 10% | 90 | 语义边界明确；多个核心对象 Schema 缺失 |
| 来源、版本、证据与独立性 | 10% | 94 | Source/SourceFamily/EIG/Case/Evidence 边界明确；无独立实测 |
| 生命周期、权限、撤回与恢复 | 10% | 91 | 协议设计存在；跨仓库运行和撤回传播未验证 |
| 工作流、人机协作和异常处理 | 8% | 91 | 九条业务工作流和人工关口明确；无可用性测试 |
| 检索、上下文与能力路由 | 8% | 92 | 继承 19/20，任务级上下文与能力路由清晰；未实测 |
| 跨仓库合同与可扩展性 | 8% | 89 | 引用/事件合同已草拟；无完整 API/Event 运行闭环 |
| Benchmark、测试和质量治理 | 6% | 87 | 200/12/20 方案与 Gate 已设计；金标和独立 Benchmark 未建立 |
| 成本、规模和运维可行性 | 4% | 90 | 成本账本和分阶段路线明确；没有真实单位成功成本/性能数据 |
| **加权总分** | **100%** | **91.52** | 按固定权重计算 |

计算口径：Σ(单项评分 × 权重) / 100 = 91.52。

**未达到 95/100 目标。** 第 10 项 89、第 11 项 87，均低于单项 90 的要求。即使加权总分达到 95，阻断问题也不能由其他高分抵消。

## 4. 评分与实证状态必须分开

| 项目 | 本轮结果 |
|---|---|
| 设计评审 | 91.52/100（角色化自审，不是独立专家共识） |
| 独立外部专家 | 0 |
| 独立 AI 子代理 | 0 |
| 正式用户访谈 | 0 |
| 人工金标关系判断 | 0 |
| 独立语义 Benchmark | 0 组已执行 |
| 200/12/20 Benchmark | 仅设计，未运行 |
| 新增生产 Schema | 0 |
| 业务代码实现 | 0 |
| 数据库变更 | 0 |
| temp-books 正文读取 | 0（本轮仅读取处理状态报告） |
| temp-books 批量处理 | 0 |
| PR #1 合并 | 未执行 |

## 5. 阻断问题

| ID | 阻断 | 解锁条件 |
|---|---|---|
| BLK-01 | 首要用户和首个真实任务未获产品 Owner 确认 | 确认 MVP 角色、任务、成功标准 |
| BLK-02 | Schema README 与当前 Schema 文件不一致，核心对象覆盖缺失 | 语义、Owner、生命周期、正反例收敛后再补 Schema |
| BLK-03 | 跨仓库 API/Event 合同未运行 | 明确最小合同、版本和幂等规则并验证 |
| BLK-04 | 200/12/20 独立 Benchmark 未建立/执行 | 完成合成预期集、独立金标流程和回归 |
| BLK-05 | 真实样本 Manifest 尚未授权 | 明确路径、哈希、权利、范围、操作和用户批准 |
| BLK-06 | ai-life-system Repository contract validation 当前失败 | 对应 Owner 修复并重新运行 |
| BLK-07 | Ebook Library PR #1 仍 Draft/dirty | PR Owner 完成迁移、引用和 CI 审计；本任务不合并 |
| BLK-08 | 无独立用户任务和成本数据 | 受控试点与真实任务 Benchmark |

## 6. 重要决策记录

| 决策 ID | 决策 | 状态 |
|---|---|---|
| D-01 | 25 号 R2 继续作为跨仓库唯一 Owner 基线 | accepted |
| D-02 | 26/27 保留为 R2.1 历史执行与审计记录；R2.1 仍 BLOCKED | accepted |
| D-03 | R3.1 内容转换与知识语义处理严格分层 | accepted |
| D-04 | 不建立第二套 CanonicalKnowledge | accepted |
| D-05 | SourceFamily 与 EvidenceIndependenceGroup 分离 | accepted |
| D-06 | Case、Evidence、MetadataEvidence 分离 | accepted |
| D-07 | 语义相似/Embedding/聚类只做候选召回 | accepted |
| D-08 | 初始 MVP 建议文件/Git 优先，暂不选数据库 | proposed |
| D-09 | 向量/图/RAG 不作为前置技术 | accepted |
| D-10 | 初始产品建议单维护者/小团队内部工作台 | pending user confirmation |
| D-11 | V0 合成案例先行；未经 Manifest 不读取 temp-books | accepted |
| D-12 | Skill/Workflow 在稳定任务通过测试后逐个晋级；Agent 不默认 | accepted |

## 7. 下一阶段唯一入口

下一阶段建议为：

**AI-NATIVE-KNOWLEDGE-ASSET-R2.2 — 核心对象语义收敛、Schema 完整性修复与 V0 合成 Benchmark。**

唯一任务书见：

[39_R2.2语义模型收敛与V0合成Benchmark执行任务书.md](./39_R2.2语义模型收敛与V0合成Benchmark执行任务书.md)

下一阶段不应直接进入生产业务开发，也不应读取 temp-books。先解决对象语义、Schema 合同和合成回归，再决定是否进入 V1 受控样本。

## 8. 最终结论

BMAD R1 的研究文档产出已经写入 VizTell main；系统需求、产品定义、PRD、领域边界、总体架构、业务工作流、Benchmark、安全/版权和 MVP 路线均有正式研究入口。

但**文档交付完成 ≠ 系统实现完成 ≠ 语义验证通过**。当前只有 A0 限定范围基线通过；A1–A8 研究成果形成，但产品、Schema、运行合同、独立 Benchmark 和真实样本 Gate 仍有阻断。下一轮必须按 39 号任务书推进。
