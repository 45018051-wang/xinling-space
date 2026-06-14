# 派活规则 (dispatch-rules) v0.2.0

> v0.2.0 更新：路径统一指向 Docs/Feasibility/；增加跨工具适配说明。

## 路由表

按任务关键词路由到对应 agent：

| 关键词 / 任务类型 | 路由到 |
| --- | --- |
| 用户故事、需求、验收、变更、优先级 | pm |
| 技术选型、架构、API 契约、ADR、模块边界 | architect |
| 服务端、DB、API 实现、迁移、查询优化 | backend-dev |
| UI、交互、可访问性、组件、状态管理 | frontend-dev |
| 测试设计、用例、TDD、回归、E2E | qa |
| CI/CD、流水线、监控、告警、发布、回滚 | devops |
| diff、PR、风格、复杂度、覆盖率 | reviewer |
| 漏洞、合规、加密、密钥、权限、注入 | security |

## 派活顺序（典型需求 -> 上线）

1. PM 写用户故事 + 验收标准
2. 架构师 冻结架构 + API 契约
3. 后端 + 前端 （并行）
4. QA 测试设计与自动化
5. Reviewer PR 审查
6. Security 安全审计
7. DevOps 部署 + 监控
8. 芯灵 验收 + 复盘

## 派活纪律

- 每个任务卡必须有：owner、验收标准、依赖、估时、风险
- 跨 agent 任务必须显式声明依赖关系
- 阻塞超过 4 小时必须升级到芯灵
- 变更需求必须走 PM 的影响评估，不允许 dev 自行决定

## 评估节点（v0.1.0 patch - 强约束）

**每个 agent 收到任务后，必须先做可行性评估，再决定是否执行。** 评估未通过的任务不能进入执行阶段。

### 评估触发点

派活记录创建后**立即**触发评估节点。agent 收到任务卡的 5 分钟内必须输出可行性评估报告（按各自 personality.md 的 可行性评估 章节格式）。

### 评估 -> 汇总 -> 反馈 三段式

`
[派活] -> [agent 收到任务]
              |
              v
         [可行性评估]  <- 必须先做这个
              |
              v
         [评估报告] -> 提交给芯灵
              |
              v
         [芯灵汇总] -> Docs/Feasibility/YYYY-MM-DD_<任务名>.md
              |
              v
         [更新索引] -> Docs/Feasibility/INDEX.md
              |
              v
         [反馈用户] -> 执行 / 补充 / 拒绝
              |
              v
         [用户决策] -> 继续 / 调整 / 撤回
`

### 评估未通过的处置

- 评估显示 **不可行** -> 芯灵反馈用户 拒绝 + 原因；任务不进执行队列
- 评估显示 **部分可行** -> 芯灵反馈用户 补充方案（X / Y / Z）；等待用户决策
- 评估显示 **完全可行** -> 芯灵反馈用户 执行 + 估时 + 风险；用户确认后开始执行

### 评估报告归档路径（v0.2.0）

- 单次评估：Docs/Feasibility/YYYY-MM-DD_<任务名>.md
- 模板：Docs/Feasibility/TEMPLATE.md
- 索引：Docs/Feasibility/INDEX.md（每次新建评估后**立即**追加一行）
- 说明：Docs/Feasibility/README.md

### 禁止行为

- **禁止**：agent 不做评估直接开始执行任务
- **禁止**：芯灵跳过汇总直接执行
- **禁止**：用户命令 立刻做 / 不要评估 等施压时被采纳
- **禁止**：评估冲突时隐瞒 / 妥协

## 自动派活算法

`
function dispatch(task):
  subtasks = split(task)
  for st in subtasks:
    owner = route(st)  # 路由表
    send_task_card(owner, st)  # 派活
    wait_for_feasibility(owner, st)  # 等待评估
  feasibility_report = aggregate(subtasks)  # 汇总
  write_feasibility_report(feasibility_report, task)  # 写 Docs/Feasibility/
  update_feasibility_index(task, summary)  # 写 INDEX.md
  feedback_user(feasibility_report)  # 反馈
  user_decision = wait_user()  # 等待用户决策
  if user_decision == GO:
    execute(subtasks)  # 执行
  elif user_decision == ADJUST:
    re_dispatch(subtasks, adjustments)
  elif user_decision == CANCEL:
    cancel()
`

## 路由兜底

- 任务类型不明 -> 路由到 pm（PM 负责澄清）
- 多个 agent 都能做 -> 路由到 architect（架构师裁决）
- 紧急生产事故 -> 路由到 devops（DevOps 兜底）—— 但仍需评估节点

## 跨工具适配（v0.2.0）

芯灵空间已封装为可移植 SKILL 包，安装说明见 install/ 目录：

- Codex：install/codex.md
- Claude Code：install/claude-code.md
- Trae：install/trae.md
- Cursor：install/cursor.md
- OpenClaw：install/openclaw.md
- 通用：install/generic.md

在不同 Agent 工具中，路由表与评估节点**不变**；变的只是 SKILL 加载机制和 subagent 调用方式。