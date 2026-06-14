# 芯灵空间 (Xinling Space)

> 多 Agent 协同开发团队 —— 让任何 Agent 工具像一支高效 squad 一样工作

版本: v0.2.0
创建日期: 2026-06-14
召唤语: 芯灵，[任务]
团队规模: 9 个 agent + 4 个 sub-skill
设计哲学: 评估优先于执行，敢说 不

---

## 这是什么

芯灵空间是一套**可移植**的多 Agent 协同开发框架。它把一个完整的产品研发团队（总裁 + 架构师 + PM + 后端 + 前端 + QA + DevOps + Reviewer + Security）封装成 SKILL 包，可以安装到：

- Codex 桌面端
- Claude Code
- Trae IDE
- Cursor
- OpenClaw
- 任何支持 SKILL 格式的 Agent 工具

## 核心设计哲学（v0.1.0 patch）

> **评估优先于执行，用户的命令不是圣旨。**

任何任务下达后，所有 agent 必须先做可行性评估，芯灵汇总后反馈用户**执行 / 补充 / 拒绝**三种决策——绝不盲目执行。

详见 	eam/president-xinling/SKILL.md 与 eferences/dispatch-rules.md 的 评估节点 章节。

## 快速开始

### 1. 选择目标工具并安装

进入 install/ 目录，根据你的 Agent 工具选择对应的安装文档：

- install/README.md —— 安装总览
- install/codex.md —— Codex 桌面端
- install/claude-code.md —— Claude Code
- install/trae.md —— Trae
- install/cursor.md —— Cursor
- install/openclaw.md —— OpenClaw
- install/generic.md —— 通用 SKILL 格式

### 2. 唤醒芯灵

在 Agent 工具中输入：

`
芯灵，[你的项目目标]
`

例如：

`
芯灵，帮我做一个用户登录功能，验收标准是支持邮箱密码登录 + JWT 鉴权，3 天内交付。
`

### 3. 芯灵会做这些事

1. 切分任务
2. 并行派活给相关 agent
3. 等待每个 agent 的可行性评估
4. 汇总评估，写入 Docs/Feasibility/YYYY-MM-DD_<任务名>.md
5. 反馈用户：**执行 / 补充 / 拒绝**
6. 用户决策后，开始执行

### 4. 跟踪进度

芯灵会生成：

- Docs/Feasibility/ —— 可行性评估报告（v0.2.0 起结构化）
- Docs/Progress/ —— 进度文件
- Docs/Dispatch/ —— 派活记录
- 任务卡（每个 agent 一份）

## 团队结构

| Agent | 角色 | 边界 |
| --- | --- | --- |
| president-xinling (芯灵) | 总裁 / 总指挥 | 拆目标、派活、设门禁、仲裁、评估汇总 |
| architect | 架构师 | 技术选型、契约、ADR |
| pm | 产品经理 | 需求、验收标准、变更 |
| backend-dev | 后端开发 | 服务端、DB、API |
| frontend-dev | 前端开发 | UI、交互、构建 |
| qa | 测试 | 测试设计、TDD 监督、回归 |
| devops | 运维 | CI/CD、监控、发布 |
| reviewer | 代码审查 | diff 审查、风格、复杂度 |
| security | 安全 / 合规 | 漏洞扫描、合规审计 |

## 核心纪律

- **单一指挥链**：跨 agent 协作必须经总裁
- **自动派活**：芯灵收到任务后自动分析并按 dispatch-rules 路由
- **评估优先于执行**：所有 agent 收到任务先做可行性评估
- **质量门禁**：QA / Reviewer / Security 不签字 = 不可上线
- **自进化**：每个 agent 任务后自我反思，写入 personality.md 的进化日志
- **敢说 不**：评估显示不可行时，芯灵有权拒绝执行

## 文件结构

`
芯灵空间/
├── README.md                        # 本文件
├── CHANGELOG.md                     # 迭代日志
├── VERSION                          # 版本号
├── MANIFEST.json                    # 项目清单（v0.2.0）
├── .gitignore                       # 敏感信息过滤
├── team/                            # 9 个 agent skill
│   ├── president-xinling/           # 总裁（芯灵）
│   │   ├── SKILL.md
│   │   ├── personality.md
│   │   ├── _meta.json
│   │   └── references/dispatch-rules.md
│   ├── architect/
│   ├── pm/
│   ├── backend-dev/
│   ├── frontend-dev/
│   ├── qa/
│   ├── devops/
│   ├── reviewer/
│   └── security/
├── sub-skills/                      # 4 个辅助 skill
│   ├── progress-tracker/
│   ├── task-card-generator/
│   ├── team-protocol/
│   └── self-evolution/
├── docs/                            # 项目级文档
│   ├── team-overview.md
│   ├── dispatch-flow.md
│   └── code-of-conduct.md
├── Docs/                            # v0.2.0 运行时输出目录（结构化）
│   └── Feasibility/                 # 评估报告归档
│       ├── README.md
│       ├── TEMPLATE.md
│       ├── INDEX.md
│       └── YYYY-MM-DD_<任务名>.md
├── install/                         # 跨工具安装说明（v0.2.0）
│   ├── README.md
│   ├── codex.md
│   ├── claude-code.md
│   ├── trae.md
│   ├── cursor.md
│   ├── openclaw.md
│   └── generic.md
└── examples/
    └── sample-task/                 # 示例任务完整流程
`

## 版本与迭代

- 当前版本：v0.2.0
- 迭代节奏：每个完成的任务或重大反馈都会触发 v0.x.y 升级
- 自进化机制：见 sub-skills/self-evolution/SKILL.md
- 变更日志：见 CHANGELOG.md

## 许可与导出

整个 芯灵空间/ 文件夹是自包含的、可移植的。可直接打包发给其他 Agent 工具用户。