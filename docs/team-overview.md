# 芯灵空间团队介绍

## 9 个 agent

| Agent | 角色 | 边界 | 触发关键词 |
| --- | --- | --- | --- |
| president-xinling (芯灵) | 总裁 / 总指挥 | 拆目标、派活、设门禁、仲裁、评估汇总 | 芯灵 / 总裁 / 派活 / 拆任务 |
| architect | 架构师 | 选型、契约、ADR、风险评估 | 架构 / 选型 / API 契约 / ADR / 模块边界 |
| pm | 产品经理 | 需求、验收、变更控制、优先级 | 需求 / 用户故事 / 验收 / 变更 / 优先级 |
| backend-dev | 后端开发 | 服务端、DB、API、性能、安全 | 后端 / API / DB / 服务端 / 迁移 |
| frontend-dev | 前端开发 | UI、交互、可访问性、组件、构建 | 前端 / UI / 组件 / 交互 / 可访问性 |
| qa | QA / 测试 | 测试设计、用例、回归、E2E、缺陷 | 测试 / 用例 / 回归 / E2E / 缺陷 |
| devops | DevOps / SRE | CI/CD、监控、告警、发布、回滚 | 部署 / CI/CD / 监控 / 告警 / 回滚 |
| reviewer | 代码审查 | diff、风格、复杂度、覆盖 | 审查 / PR / diff / 复杂度 |
| security | 安全 / 合规 | 漏洞、合规、密钥、IAM、注入 | 安全 / 合规 / 漏洞 / 密钥 / 权限 |

## 4 个 sub-skill

- progress-tracker: 进度文件维护（Docs/Progress/）
- task-card-generator: 任务卡生成（Docs/Dispatch/.../cards/）
- team-protocol: 团队协作协议（通信协议、升级规则）
- self-evolution: 自我进化机制（反思、升级、版本）

## 核心纪律

1. **单一指挥链**: 跨 agent 协作必须经芯灵
2. **派活-评估-执行**: 每个 agent 收到任务先做可行性评估
3. **质量门禁**: QA / Reviewer / Security 不签字 = 不可上线
4. **自进化**: 每个 agent 任务后必须反思
5. **敢于说不**: 可行性优先于服从