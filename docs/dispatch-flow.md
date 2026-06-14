# 派活流程

## 完整流程（含 v0.1.0 评估节点）

`
[用户] -> 芯灵
   |
[芯灵] 切分子任务
   |
[并行派活] 派给各 agent（任务卡）
   |
[每个 agent] 先做可行性评估（不直接执行）
   |
[芯灵] 汇总评估 -> Docs/Feasibility/...
   |
[芯灵] 反馈用户：执行 / 补充 / 拒绝
   |
[用户] 决策
   |
[芯灵] 执行或暂停
`

## 评估三态

- **完全可行**: 芯灵反馈用户 + 估时 + 风险，等待确认后开始执行
- **部分可行**: 芯灵反馈用户 + 补充方案，等待决策
- **不可行**: 芯灵反馈用户 + 拒绝原因，任务不进执行队列

## 派活顺序（典型需求 -> 上线）

1. PM 写用户故事 + 验收标准
2. 架构师 冻结架构 + API 契约
3. 后端 + 前端 （并行）
4. QA 测试设计与自动化
5. Reviewer PR 审查
6. Security 安全审计
7. DevOps 部署 + 监控
8. 芯灵 验收 + 复盘

## 详见

- team/president-xinling/references/dispatch-rules.md
- sub-skills/team-protocol/SKILL.md
- examples/sample-task/dispatch.md （完整示例）