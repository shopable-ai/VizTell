# ChatGPT 网页端使用说明

## 结论

推荐把本目录作为通用方法来源，在 ChatGPT 网页端建立独立 Project，通过 Project Instructions 触发方法，通过 Project Sources 提供细节资料。不要把全部方法正文塞入账号 Memory。

## 三种载体职责

| 载体 | 保存什么 | 不适合保存什么 |
|---|---|---|
| Account Memory | 跨项目稳定的用户偏好和协作习惯 | 完整方法正文、易变化的仓库状态 |
| Project Instructions | 当前 Project 的默认触发规则、阶段选择和行为约束 | 大段方法百科和每个业务的实时事实 |
| Project Sources | 方法说明、研究基线、模板、项目文档 | 取代 GitHub 的正式权威版本 |

Project Memory / 历史对话有助于上下文连续，但不应作为完整、逐条可控的知识数据库。重要结论应显式保存为来源文件。

## 通用方法 Project

1. 创建独立 Project：AI-Native R&D Method — BMAD + Spec Kit。
2. 上传本目录的 01–05、07、08 文件到 Project Sources。
3. 把 06 的正文复制到 Project Instructions。
4. 新建对话，使用 07 启动。
5. 用 08 的测试验证是否正确触发。

## 业务 Project

对 Mirror Web、OpenDesk、VizTell 等业务 Project：
- 复制 06 的通用触发规则到对应 Project Instructions；
- 上传当前任务需要的方法文件，不必每次上传所有方法资料；
- 业务目标、架构基线、需求、当前状态和代码证据仍以业务仓库为权威；
- 方法资料不能覆盖业务项目已经批准的决策。

## 触发是否准确

上传不等于自动触发。Instructions 必须明确哪些用户输入触发哪种方法，并用真实新对话测试。若模型未读取某个 Source，应明确要求读取；不能声称已经使用未读文件。

## 能力边界

ChatGPT 网页端上传 Markdown 不会安装 BMAD Skills、Agents、Spec Kit CLI 或其脚本。该资料包提供的是网页端可执行的对话方法和质量规则。需要实际运行 CLI、脚本或写入代码时，应使用具备相应工具和仓库权限的编码环境。

## 数据安全

不要上传 API Key、Token、密码、私钥或不必要的个人敏感信息。私有代码和商业资料上传前，检查账号 Data Controls 和组织政策。
