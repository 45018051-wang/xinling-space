---
name: progress-tracker
description: |
  芯灵空间进度跟踪 sub-skill。负责维护 Docs/Progress/YYYY-MM-DD_<任务名>.md 进度文件，
  记录每个子任务的状态、阻塞、风险。每 4 小时或状态变化时更新。
  当芯灵启动新任务、或收到状态更新时触发。
metadata:
  short-description: 芯灵空间 - 进度跟踪
  team_role: sub-skill
---

# 进度跟踪 (progress-tracker)

## 职责

1. 创建并维护 Docs/Progress/YYYY-MM-DD_<任务名>.md 进度文件
2. 跟踪每个子任务的状态（待办 / 进行中 / 阻塞 / 完成 / 取消）
3. 标记阻塞点和责任人
4. 维护风险登记册
5. 任务结束时生成复盘条目

## 进度文件路径

Docs/Progress/YYYY-MM-DD_<任务名>.md

## 进度文件模板

见 	emplates/progress.md

## 更新节奏

- 子任务状态变化时立即更新
- 无变化时每 4 小时刷新一次时间戳
- 阻塞超过 2 小时升级到芯灵

## 输出契约

- 进度文件存在且最新
- 状态总览表与 Docs/Dispatch/ 一致
- 风险登记册有 mitigation

## 与其他 agent 的接口

- 芯灵：接收任务启动信号，输出进度文件
- 各 agent：状态变化时主动汇报
- 用户：可读取进度文件