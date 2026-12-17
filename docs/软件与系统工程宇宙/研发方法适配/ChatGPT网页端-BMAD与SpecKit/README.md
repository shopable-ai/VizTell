# ChatGPT 网页端 BMAD + Spec Kit 方法适配

> 状态：R1 · 2026-12-15  
> 性质：VizTell 通用研发方法研究中的网页端适配规范；不是 BMAD 或 Spec Kit 官方发行包，也不是已安装的 Skills。

## 重要结论

本专题解决：用户在 ChatGPT 网页端持续提供零散想法、背景、历史经验和技术设想时，如何让 AI 稳定进行需求发现、产品规划、规格化和质量检查，而不是每次从头开始、过早生成 PRD 或在执行中漂移。

- **BMAD 是上游主方法**：按当前问题选择 Ingest、Brainstorming、Forge Idea、Deep Recon、PRFAQ、Clarify、Plan 等能力。
- **Spec Kit 是下游规格与交付方法**：将清晰需求转成 Spec、技术 Plan、Tasks，并通过 Clarify、Checklist、Analyze、Converge 控制质量。
- **ChatGPT Project Instructions 负责触发**；Project Sources 提供方法参考；业务仓库的已批准文档、代码和测试证据仍是业务真相来源。
- 上传 MD 不等于安装 BMAD Skills 或 Spec Kit CLI。网页端执行的是方法适配后的对话工作流，不应声称执行了官方斜杠命令。

## 最终使用方向

以下为 BMAD × Spec Kit 网页端方法与实际研发执行、验证及经验复用的总体链路（目标使用视图，不代表各环节已通过实际验收）。

```mermaid
flowchart TD
    A[用户自然语言输入] --> B[BMAD 需求发现与产品规划]
    B --> C[Spec Kit 规格与任务设计]
    C --> D[Codex / Agent 实际执行]
    D --> E[测试与证据验收]
    E --> F{是否满足目标}
    F -->|否| G[缺陷记录与增量修复]
    G --> D
    F -->|是| H[成果与经验沉淀]
    H --> I[后续项目复用]
```

## 文件导航

| 文件 | 用途 |
|---|---|
| [01 BMAD 触发路由与需求发现](01_BMAD_触发路由与需求发现.md) | 从零散输入判断该用哪种探索方法 |
| [02 BMAD 产品定义与项目规划](02_BMAD_产品定义与项目规划.md) | 从清晰意图形成产品、PRD、Initiative、Epic、Story |
| [03 Spec Kit 规格驱动流程](03_SpecKit_规格驱动流程.md) | Specify、Clarify、Plan、Tasks、Analyze、Implement、Converge |
| [04 质量门禁与防漂移](04_质量门禁与防漂移.md) | 证据分类、需求追踪、缺陷修复和验收 |
| [05 ChatGPT 网页端使用说明](05_ChatGPT网页端使用说明.md) | Project Sources、Instructions、启动与使用 |
| [06 Project Instructions 模板](06_Project-Instructions.md) | 复制到 ChatGPT Project 设置 |
| [07 新对话启动提示词](07_新对话启动提示词.md) | 新对话恢复上下文并开始工作 |
| [08 网页端触发验收测试](08_网页端触发验收测试.md) | 验证是否真的按方法触发 |

## 推荐使用方法

1. 创建独立 ChatGPT Project：AI-Native R&D Method — BMAD + Spec Kit。
2. 将本目录的 01–05、07、08 上传到 Project Sources。
3. 将 06 的正文复制到 Project Instructions。
4. 使用 07 启动新对话，并按 08 执行验收。
5. 业务 Project 只复制核心 Instructions，并按任务上传需要的方法文件；不要把业务 Project 的目标、架构或状态放进本方法目录。

## 与 VizTell 现有知识的关系

本目录是 **ChatGPT 网页端适配专题**，不新建通用需求本体、研发生命周期或工程治理协议。通用研究继续复用：
- [AI 原生研发总体框架](../../00_AI原生研发总体框架与关键结论.md)
- [研发工作流与工程能力关系](../../07_研发工作流与工程能力关系.md)
- [需求推理与需求工程](../../需求推理与需求工程/README.md)
- [推理与盲区审计](../../推理与盲区审计/README.md)

正式工程执行协议、审批、权限、证据和验收权威仍由 AI-Project-OS 现行契约定义；真实产品事实由对应业务仓库维护。

## 官方来源与本次版本基线

### BMAD Method
- 仓库：https://github.com/bmad-code-org/BMAD-METHOD
- 本次读取的 main Commit：466d3822ba28eeff215d08a52500b2aa4df06cf3（2026-12-13）
- 重点参考：Clarify the Idea、Write a PRD、Plan the Work、Design UX and Architecture、Ticket Tree、Brainstorming Skill、Forge Idea Skill。

### GitHub Spec Kit
- 仓库：https://github.com/github/spec-kit
- 本次读取的 main Commit：88a1d6ca2c67abb2b0069bd3e77b1d869582a76d（2026-12-14）
- 重点参考：Agentic SDD、Agentic Idea Assessment、Assessment Guide、Specify / Clarify / Plan / Tasks templates。

版本是本次研究读取时的快照，不代表上游永久不变。更新本专题前应重新检查官方 main、变更记录和关键工作流，不要把旧版命令或模板直接混入新版。

## 当前验证状态

本目录提供网页端可使用的规则、提示词和测试用例；**是否能在目标账号、目标 Project 中稳定触发，仍需按 08 实测**。上传成功、Instructions 保存成功与触发验收通过是不同状态。
