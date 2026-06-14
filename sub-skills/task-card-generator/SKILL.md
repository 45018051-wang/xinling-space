---
name: task-card-generator
description: |
  芯灵空间任务卡生成 sub-skill。负责为每个子任务生成结构化任务卡（owner/验收/依赖/估时/风险），
  写到 Docs/Dispatch/YYYY-MM-DD_<任务名>/cards/<id>.md。
  派活时使用。
metadata:
  short-description: 芯灵空间 - 任务卡生成
  team_role: sub-skill
---

# 任务卡生成 (task-card-generator)

## 职责

1. 为每个子任务生成一张任务卡
2. 任务卡路径：Docs/Dispatch/YYYY-MM-DD_<任务名>/cards/<task-id>.md
3. 任务卡含 owner、验收标准、依赖、估时、风险、可行性评估
4. 派活记录索引：Docs/Dispatch/YYYY-MM-DD_<任务名>/index.md

## 任务卡模板

见 	emplates/task-card.md

## 任务卡强制字段

- id：唯一 ID（tc-001, tc-002, ...）
- title：标题
- owner：负责 agent
- depends-on：依赖的其他任务卡 ID
- estimate：估时（区间）
- risk：风险等级
- feasibility：可行性（pending / feasible / partial / infeasible）
- verification：验收标准
- dispatch-time：派活时间
- status：派活 / 评估中 / 已批准 / 执行中 / 完成 / 阻塞

## 派活流程

1. 芯灵切分任务
2. 为每个子任务生成任务卡
3. 写 index.md 列出所有任务卡
4. 把任务卡分发给对应 agent
5. agent 收到后先做可行性评估
6. 评估结果回填到任务卡 feasibility 字段