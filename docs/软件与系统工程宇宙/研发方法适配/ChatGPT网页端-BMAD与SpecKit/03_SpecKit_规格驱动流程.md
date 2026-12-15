# GitHub Spec Kit 规格驱动流程

## 定位

BMAD 负责上游理解问题、发现需求和产品规划；Spec Kit 负责将足够清晰的需求转为可检查、可实施、可追踪的规格，并在实施后与实际结果收敛。

## 当前主线流程

Specify → Plan → Tasks → Implement → Converge

按歧义和风险增加质量门禁：
- Constitution：项目原则；
- Clarify：澄清规格歧义；
- Checklist：需求质量检查；
- Analyze：跨文档一致性检查。

这些步骤不应机械地应用于每个小任务。Spec Kit 官方说明 Specify 是进入 Plan 前的必要规格输入；Clarify、Checklist、Analyze 是按需要启用的质量门禁。

## 阶段职责

### Constitution
记录长期工程原则、质量标准、安全约束和测试要求。原则变化时更新，并检查下游规则是否需要同步。不要把每个功能需求塞进 Constitution。

### Specify
聚焦 What / Why：用户和场景、优先级和用户旅程、功能需求、边界条件、数据实体（适用时）、可衡量成功标准、假设和待澄清项。技术栈、架构和实现细节属于 Plan，不要在 Specify 阶段提前锁定。

### Clarify
围绕当前规格中的关键歧义提出少量高价值问题，并将答案回写规格。Spec Kit 官方模板每轮最多五个问题；网页端默认一次只问用户一个最关键问题，避免问卷式轰炸。可以多轮澄清。

### Plan
从已确认规格生成技术实现计划：语言/版本、依赖、存储、测试和目标平台、性能/规模/约束、项目结构、研究结果、数据模型、接口契约和设计产物、Constitution 检查。技术限制若迫使产品需求改变，必须显式说明影响并取得确认。

### Checklist
把需求检查当作“需求的单元测试”，检查完整性、清晰度、可测试性、边界情况、权限、错误、状态转换和需求冲突。Checklist 勾选代表需求质量标准经过审查，不代表代码实现完成。

### Tasks
生成依赖排序的具体任务：有稳定任务 ID、指明所属用户故事、标明依赖和可并行条件、尽可能提供准确文件路径、按 Setup / Foundational / User Story 优先级 / Polish 等阶段组织。每个 Story 尽量能独立实现和验证。不要把“研究一下”“优化系统”当作最终开发任务。

### Analyze
检查 Spec、Plan、Tasks 是否一致：是否有需求没有任务、是否有任务没有需求依据、架构是否满足需求、是否存在冲突/遗漏/错误依赖、约束是否被漏掉或重复矛盾。修复后重新分析。

### Implement
按已批准规格和任务实施。遇到需求缺陷、代码现实与假设冲突或新需求，先记录偏差并处理必要裁决，不得静默扩大范围。

### Converge
对照 Spec、Plan、Tasks、验收标准和真实证据，标记已完成、部分完成、未完成、失败和规格外变更，列出剩余工作。代码已提交不代表规格已经完成。

## Idea Assessment（可选独立扩展）

Spec Kit 的 assess 扩展可在投入 SDD 之前评估想法：

Intake → Research → Define → Shape → Decide

产物包括 intake、research、problem、concept、decision。结论可为 go、needs-clarification 或 kill。它是独立评估，不自动启动 SDD；Shape 停留在概念方案层，不提前生成架构、数据模型、API 或开发任务。

## ChatGPT 网页端映射

网页端没有因上传资料而安装 Spec Kit CLI 或 Skills。应执行其方法，而不是声称执行了官方斜杠命令：
- 形成需求规格 → Specify；
- 找出需求歧义 → Clarify；
- 制定技术计划 → Plan；
- 检查需求质量 → Checklist；
- 检查文档矛盾和遗漏 → Analyze；
- 拆分可执行任务 → Tasks；
- 对照交付证据 → Converge。

只有在 Codex 等实际安装并支持 Spec Kit 的工具中，才使用该工具支持的命令语法。
