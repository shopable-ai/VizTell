# BMAD R1 · A7 Benchmark、质量、安全、版权与 Manifest Gate

**状态**：验证/治理设计稿；未执行独立语义 Benchmark  
**权威依据**：13、21、22、25、27、29  
**当前数据阶段**：V0（框架与合成案例阶段）

## 1. 验证层次必须分开

| 层 | 验证对象 | 典型指标/证据 | 不能替代 |
|---|---|---|---|
| V1 文件与资源 | 文件身份、哈希、资源完整性 | SHA-256、路径映射、缺失文件 | 内容保真 |
| V2 Markdown 结构 | 标题、列表、表格、链接、围栏 | 结构检查、渲染检查 | 原文语义完整 |
| V3 内容保真 | OCR、段落、图片、数字、表格 | 原图对照、逐项转写核验 | 知识抽取 |
| V4 来源定位 | SourceVersion、Anchor、版本映射 | 回源成功率、锚点准确性 | 语义正确性 |
| V5 知识提取 | Claim/Case/Evidence 类型和内容 | 人工金标 Precision/Recall、遗漏率 | Canonical 等价 |
| V6 候选召回 | 重复/关系候选 | Recall@K、候选覆盖、噪声 | 正式关系正确 |
| V7 语义裁决 | 等价、条件、范围、冲突 | Precision、Recall、False Merge、False Split、拒判 | 独立证据正确 |
| V8 来源/证据独立性 | SourceFamily、EvidenceIndependenceGroup | 分组准确率、伪多源误判率 | 命题增量 |
| V9 KnowledgeDelta | 条件、边界、机制、证据、反例变化 | Delta 分类准确率 | 任务价值 |
| V10 检索与上下文 | 最小充分上下文、引用、Unknown | Citation accuracy、Context sufficiency、Token cost | Skill 成功 |
| V11 能力执行 | Skill/Workflow/Agent | Task success、失败恢复、回归 | 知识真实性 |
| V12 权限与撤回 | Rights/Access Policy 传播 | Unauthorized access=0、传播完整性 | 性能 |
| V13 生命周期恢复 | 发布、回滚、拆分、合并恢复 | Rollback success、ID stability | 语义正确性 |
| V14 系统运营 | 延迟、成本、审核负担 | Cost/run、latency、manual review time | 用户价值 |
| V15 用户结果 | 真实任务和决策结果 | Task outcome、时间/错误成本变化 | 独立 Benchmark |

设计评分、结构脚本、OCR 对照、人工金标、独立语义 Benchmark、真实用户任务和成本实测分别报告。不得用一个总分掩盖阻断错误。

## 2. Benchmark 结构

继承 25 号已有 200/12/20 规划，不建立重复规模口径：

- 200 组关系判断；
- 12 个多成员知识簇；
- 20 个真实使用问题。

建议分层：

1. 200 组候选判断覆盖 17 号 G5：exact_duplicate、textual_variant、paraphrase_equivalent、alias_of、same_mechanism、contains、is_contained_by、refines、supplements、adds_condition、adds_boundary、adds_scope、adds_mechanism、adds_method_step、adds_evidence、adds_independent_evidence、adds_case、adds_counterexample、supports、weakens、refutes、updates、supersedes、replaces、obsolete_because_of、conflicts_with、depends_on、unrelated、uncertain_pending_review；
2. 正式 RelationAssertion 的关系枚举以 14 号第 15 节为准，按 Concept、Proposition/Mechanism、Provenance/Version、Capability 四类校验；候选分类标签不得直接写成正式关系枚举；
3. insufficient_evidence、unknown、not_evaluated 等属于裁决状态/字段语义，不是关系类型；
4. 12 个多成员簇覆盖传递性陷阱、cannot-link、条件变化、共同来源转载和真正独立证据；
5. 20 个真实任务覆盖问题澄清、来源选择、证据回查、跨来源综合、上下文组装、任务反馈和停止判断。

200/12/20 是 Benchmark 规模设计，不代表当前已经有对应金标或执行结果。

## 3. 数据切分与独立性

- 按 SourceFamily 切分开发集与独立验收集；同一故事的转载、翻译、改写不得跨集合泄漏。
- 关键关系至少由未参与候选生成的审核者复核。
- 高风险或有争议的样本采用双人独立判断，分歧进入第三方/Owner 裁决；具体人力配置需在试点前确认。
- AI 生成标签不能冒充人工金标。
- 参与规则调优的样本不能再作为独立验收分母。
- 记录分子、分母、拒判数、未裁定数、来源家族分布、模型/规则/Prompt 版本。
- 对样本选择偏差、语言、地域、年代和来源类型进行分布审计。

## 4. 必须包含的反例族

继承 22 号 SYN 案例库；本轮至少确保以下反例进入 A7 验证矩阵：

| 反例 ID | 输入结构 | 预期行为 | 阻断错误 |
|---|---|---|---|
| SYN-DUP-01 | 同命题不同表达 | paraphrase candidate | 不应因措辞不同误拆 |
| SYN-COND-01 | 相同方法但适用条件不同 | adds_condition / partial relation | 不得完全等价合并 |
| SYN-EVID-01 | 多来源引用同一上游证据 | 同 SourceFamily / 单独立组 | 不得伪多源 |
| SYN-CONFLICT-01 | 相同条件下结论相反 | conflicts_with / contested | 不得折中抹平 |
| SYN-K05 | 同名异义 | 不同 Canonical | 不得按名称合并 |
| SYN-K06 | 异名同义 | alias/equivalent candidate | 不得仅凭名称误拆 |
| SYN-K07 | 新独立证据但无新命题 | 证据增量 | 不得删掉独立证据 |
| SYN-V06 | 数据不允许外部 AI | 委托被权限阻断 | 不得上传受限内容 |
| SYN-R04 | 稳定多步骤任务 | Workflow candidate | 不要过早 Agent 化 |
| SYN-R05 | 开放动态环境 | Agent candidate | 不要用固定流程假装覆盖 |
| SYN-T05 | 海量资料但当前任务只需少量 | 最小充分上下文 | 不得全库深处理/整书入上下文 |

## 5. 指标定义

| 指标 | 定义 | 说明 |
|---|---|---|
| Provenance coverage | 有效来源版本和锚点的正式知识数 / 正式知识总数 | 缺失项必须显式列出 |
| Candidate Recall@K | 金标相关关系被候选召回的比例 | 只评价召回，不评价合并 |
| Relation Precision | 被系统/审核流程判定的关系中金标正确比例 | 按关系类型分层 |
| False Merge Rate | 不等价对象被合并的比例 | 关键错误阻断 |
| False Split Rate | 等价对象被拆分的比例 | 与 false merge 分开 |
| SourceFamily accuracy | 共同起源分组正确率 | 转载/翻译陷阱 |
| Evidence Independence accuracy | 针对 Claim 的独立性判断正确率 | 与 SourceFamily 不混合 |
| Delta classification | 新案例/条件/边界/机制/证据/冲突识别准确率 | 分类型报告 |
| Citation accuracy | 回答引用与实际来源跨度匹配比例 | 不能只测 URL 存在 |
| Context sufficiency | 任务所需条件/证据/反例被覆盖的程度 | 同时检查过量噪声 |
| Task success | 真实任务是否达成预定义结果 | 需要 baseline |
| Cost per successful task | 成功任务总成本 / 成功任务数 | 包含人工审核和重试 |
| Rights violation count | 未授权读取/上传/共享/发布次数 | 目标为 0，发生即阻断 |
| Rollback success | 规定故障场景恢复成功比例 | 记录失败影响 |

阈值原则：先完成合成用例与人工金标校准，再确定非阻断指标的具体目标。不得在没有数据时宣称 95% 语义正确率。任何关键错误合并、伪造来源、权限越权、关键条件/反例丢失、不可恢复发布均为阻断项。

## 6. R3.1 与语义 Benchmark 的分离

| 阶段 | 输入 | 输出 | 验收 | 授权 |
|---|---|---|---|---|
| R3.1 内容转换 | 明确提供的原始书稿和资源 | 格式化 Markdown / OCR / 图片清单 | 原文保真、结构、图片和路径 | 内容转换授权 |
| 来源定位 | 已验收 Artifact | SourceVersion / AnchorMap / RawFragment 引用 | 版本和锚点回查 | 来源读取授权 |
| 语义提取 | Manifest 指定范围 | Claim / Case / Evidence candidates | 类型/内容金标 | 语义分析授权 |
| 关系裁决 | 候选对象 | RelationAssertion / Canonical change | 独立关系 Benchmark | 语义裁决授权 |
| 能力编译 | 已验证知识与重复任务 | Skill/Workflow candidate | 独立任务测试 | 能力发布授权 |

格式修复通过不代表语义提取通过；图片 OCR 通过不代表知识主张正确；知识候选不代表正式 Canonical。

## 7. 权限、版权和隐私治理

### 7.1 操作级权限

至少区分：

- personal_read；
- local_processing；
- OCR/derived_processing；
- external_AI_processing；
- team_share；
- public_display；
- commercial_use；
- redistribution。

Rights unknown 不等于允许。派生产物继承来源限制，除非权利依据明确允许更宽用途。

### 7.2 当前真实风险

ai-life-system 的 library-manifest 当前登记 7 个资产包；6 个 public release blocked，6 个 external AI upload denied，至少 1 个 commercial use denied。当前不能默认把这些资产上传到外部模型、公开提交或商业使用。

VizTell temp-books 当前 70 份书稿，完整 R3.1 终检 0/70；27 号五本候选 Manifest 未自动成为授权。本轮只读取处理报告，没有读取书稿正文。

### 7.3 威胁模型

| 威胁 | 风险 | 控制 |
|---|---|---|
| 文档提示注入 | 外部资料指令诱导工具执行 | 文件内容一律视为不可信数据，不赋予工具权限 |
| 权限穿透 | 检索索引或缓存返回受限内容 | 权限过滤在上下文组装前执行 |
| 来源伪造/错配 | 错误 Claim 被当事实 | SourceVersion/Anchor/证据必填或显式 Unknown |
| 语义误合并 | 不同条件或冲突结论被压成一条 | 人工裁决、cannot-link、反例集 |
| 伪多源 | 转载被误算独立证据 | SourceFamily 与 EIG 分离 |
| 权利撤回未传播 | 下游仍检索/展示旧内容 | Dependency invalidation + audit |
| 恶意附件/链接 | 解析器或浏览器风险 | 沙箱解析、禁用自动执行 |
| 租户/用户数据泄漏 | 个人/组织数据混入上下文 | 当前不做多租户；未来需访问隔离和审计 |

## 8. Validation Sample Manifest Gate

Manifest 至少包含：

~~~yaml
validation_manifest:
  manifest_id: "VM-..."
  status: proposed
  validation_goal: []
  sample_selection:
    strategy: purposive
    rationale: "..."
  samples:
    - sample_id: "VS-001"
      source_ref: "..."
      exact_path: "..."
      content_hash: "..."
      allowed_range: "..."
      purpose: "..."
      rights_basis: "..."
  prohibited_scope: []
  allowed_operations:
    read: true
    content_sampling: true
    derive_atoms: false
    compare_semantics: false
    external_ai_processing: false
    modify_source: false
    delete_source: false
  output_location: []
  reviewer: []
  promotion_rule: []
  stop_conditions: []
~~~

当前 Manifest 状态：
- 27 号五本候选书目仍是候选；
- 不能把候选路径、历史处理或报告中的书名当成授权；
- V0 阶段先用合成案例；
- V1 必须有明确样本、哈希、范围、权利依据、操作清单、输出目录和用户批准；
- 未批准前不得读取或处理 temp-books 正文。

## 9. Gate

### Gate A7-0：合成验证准备
- [ ] 关系、对象和状态语义稳定；
- [ ] Benchmark Case Schema 定义完成；
- [ ] 反例覆盖 22 号核心用例；
- [ ] 金标生成和独立复核流程明确；
- [ ] 统计口径、分子分母和拒判状态固定；
- [ ] 权限和提示注入测试已设计。

### Gate A7-1：受控样本准备
- [ ] V0 合成回归达到准入条件；
- [ ] Manifest 有精确样本和授权；
- [ ] 版权/许可和外部模型限制明确；
- [ ] 读取范围和输出位置明确；
- [ ] 数据使用日志可审计；
- [ ] 用户明确批准。

### Gate A7-2：独立 Benchmark 通过
- [ ] 独立验收集未参与规则调优；
- [ ] 关键 false merge / provenance / rights 阻断项为 0；
- [ ] 拒判和 Unknown 正确保留；
- [ ] 任务级引用和上下文通过；
- [ ] 成本和人工审核负担有真实数据。

## 10. A7 Gate 结论

Benchmark 规模、指标、反例、权限和 Manifest Gate 已形成设计；没有生成 200/12/20 金标，没有执行独立语义 Benchmark，也没有获得 temp-books 读取授权。

**A7 设计产出完成；真实数据与独立验证 Gate 未通过。** 当前保持 V0。
