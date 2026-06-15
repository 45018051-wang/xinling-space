# 派活规则 (dispatch-rules) v0.3.0

> v0.3.0 更新：模式路由（normal/urgent/teaching）+ 风险等级路由 + 风险评分强约束。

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
| 风险、评分、blast radius、影响范围 | risk-scorer (sub-skill) |

## 模式路由（v0.3.0 新增）

| 模式 | 派活粒度 | 跳过环节 |
| --- | --- | --- |
| **normal** | 全量（按上表） | 无 |
| **urgent** | 最小（仅核心 owner） | 跳过 architect 评审、跳过 teaching 注释、跳过 risk-scorer 全维度 |
| **teaching** | 全量 + 教学注释 | 无（所有 agent 都要写 教学解释） |

## 风险等级路由（v0.3.0 新增）

风险分 > 7 的任务必须额外路由：

- security：必审（高风险必签字）
- reviewer：双人 review
- 芯灵：复议 + 用户决策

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

- 每个任务卡必须有：owner、验收标准、**风险等级、回滚预案、SLA**（v0.3.0）、依赖、估时、风险
- 跨 agent 任务必须显式声明依赖关系
- 阻塞超过 4 小时必须升级到芯灵
- 变更需求必须走 PM 的影响评估，不允许 dev 自行决定
- **风险分 > 7 必须芯灵复议**（v0.3.0 强约束）

## 评估节点（v0.1.0 patch - 强约束）

**每个 agent 收到任务后，必须先做可行性评估，再决定是否执行。** 评估未通过的任务不能进入执行阶段。

### 评估触发点

派活记录创建后**立即**触发评估节点。agent 收到任务卡的 5 分钟内必须输出可行性评估报告。

### 评估 -> 风险评分 -> 汇总 -> 反馈 四段式（v0.3.0）

`
[派活] -> [agent 收到任务]
              |
              v
         [可行性评估]  <- 必须先做这个
              |
              v
         [risk-scorer 风险评分]  <- v0.3.0 新增
              |
              v
         [评估 + 风险分] -> 提交给芯灵
              |
              v
         [芯灵汇总] -> Docs/Feasibility/...md
              |
              v
         [风险分 > 7] -> 芯灵复议（v0.3.0）
              |
              v
         [反馈用户] -> 执行 / 补充 / 拒绝
              |
              v
         [用户决策] -> 继续 / 调整 / 撤回
`

### 评估未通过的处置

- 评估显示 **不可行** -> 芯灵反馈用户 拒绝 + 原因
- 评估显示 **部分可行** -> 芯灵反馈用户 补充方案
- 评估显示 **完全可行** + 风险分 ≤ 7 -> 芯灵反馈用户 执行 + 估时 + 风险
- 评估显示 **完全可行** + 风险分 > 7 -> 芯灵复议 + 风险接受签字（v0.3.0 强约束）

## 评估报告归档路径

- 单次评估：Docs/Feasibility/YYYY-MM-DD_<任务名>.md
- 模板：Docs/Feasibility/TEMPLATE.md
- 索引：Docs/Feasibility/INDEX.md
- 风险报告模板：sub-skills/risk-scorer/templates/risk-report.md

## 禁止行为

- **禁止**：agent 不做评估直接开始执行任务
- **禁止**：芯灵跳过汇总直接执行
- **禁止**：用户命令 立刻做 / 不要评估 等施压时被采纳
- **禁止**：评估冲突时隐瞒 / 妥协
- **禁止**：风险分 > 7 跳过芯灵复议（v0.3.0）

## 自动派活算法

`
function dispatch(task, mode='normal'):
  subtasks = split(task)
  for st in subtasks:
    owner = route(st, mode)  # 模式感知路由
    send_task_card(owner, st)
    wait_for_feasibility(owner, st)
    risk_score = call_risk_scorer(st)  # v0.3.0
  feasibility_report = aggregate(subtasks, risk_scores)
  write_feasibility_report(feasibility_report, task)
  update_feasibility_index(task, summary)
  if max(risk_scores) > 7:  # v0.3.0
    escalate_to_president(feasibility_report)
  feedback_user(feasibility_report, mode)
  user_decision = wait_user()
  if user_decision == GO:
    execute(subtasks)
  elif user_decision == ADJUST:
    re_dispatch(subtasks, adjustments)
  elif user_decision == CANCEL:
    cancel()
`

## 路由兜底

- 任务类型不明 -> 路由到 pm（PM 负责澄清）
- 多个 agent 都能做 -> 路由到 architect（架构师裁决）
- 紧急生产事故 -> 路由到 devops（DevOps 兜底）—— 但仍需评估节点
- 高风险任务 -> 额外路由到 security + reviewer

## 跨工具适配

安装说明见 install/ 目录。路由表 + 模式 + 风险等级 + 评估节点跨工具不变。
## v0.4.0 增量（韧性升级）

日期：2026-06-15
依赖 4 个新 references：

- [references/anti-hallucination.md](anti-hallucination.md)：反幻觉 B1-B5
- [references/memory.md](memory.md)：记忆库子系统
- [references/law.md](law.md)：法规库子系统
- [references/safety.md](safety.md)：安全哨兵子系统

### F1：反幻觉复核

任务最终输出前，芯灵对所有 agent 输出做 B1-B5 checklist 复核。

### F2：记忆层读写

- 任务开始：芯灵从记忆库检索相关历史（top-5，30 天内）
- 任务中：agent 按需 `memory.query`
- 任务结束：写入任务卡、决策、产出摘要

### F3：法规检查

任何 agent 准备执行"数据处理 / 网络请求 / 写文件 / 收集用户输入"前，调用法规库。

### F4：哨兵拦截

所有 agent 输出和工具调用都过哨兵，违反策略的立即拦截。

### 任务卡 v0.4（增量字段）

```markdown
### 子系统约束
- **反幻觉**: B1-B5 必须遵守
- **法规检查**: 是 / 否（动作类型）
- **哨兵监控**: critical / high / medium / low
- **记忆层**: 读 / 写 / 读写 / 不涉及
```

### 任务收尾清单

- [ ] 任务卡归档到记忆库 `tasks` collection
- [ ] 关键决策写入 `decisions` collection
- [ ] 复盘条目写入 `reflections` collection
- [ ] 法规检查历史写入审计
- [ ] 哨兵拦截历史写入审计
- [ ] 反幻觉复核结果写入反思

### 升级触发条件（新增）

| 触发 | 动作 |
| --- | --- |
| critical 哨兵命中 | 立即停止 + 升级用户 |
| 法规 critical 命中 | 立即停止 + 升级用户 |
| 幻觉事件 3 次 | 回滚派活 + 升级用户 |
| 4 个子系统同时故障 | 降级为"裸跑"模式 + 升级用户 |

### 故障降级

| 故障 | 降级 |
| --- | --- |
| 记忆库不可用 | 跳过记忆层读写，标注"无记忆" |
| 法规库不可用 | 暂停所有涉及合规的动作，等用户确认 |
| 哨兵不可用 | 暂停所有写操作 + 网络操作，等用户确认 |
| 反幻觉 B5 复核不可用 | 暂停任务结束，等用户手动复核 |

### 与 personality.md 的关系

- 本文件覆盖派活流程（dispatch 层）
- `personality.md` 增量覆盖单个 agent 行为约束（反幻觉 B1-B5）
- 两者必须保持一致
- 冲突时以本文件为准（派活流程是执行层）
