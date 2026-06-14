---
name: self-evolution
description: |
  芯灵空间自进化 sub-skill。每个 agent 完成任务后必须生成反思条目，
  由芯灵批准后合入 personality.md 的 进化记录 章节。
  v0.3.0 patch：新增 周复盘 机制，每周日晚 20:00 触发。
metadata:
  short-description: 芯灵空间 - 自进化 sub-skill (v0.3.0)
  team_role: sub-skill
  version: 0.3.0
  weekly_review: enabled
---

# 自进化 (self-evolution) v0.3.0

## 三大机制

### 1. 任务后反思（必做）

每个 agent 完成一次任务后，必须生成反思条目。模板见 eferences/reflection-template.md。

反思条目写到 Docs/Reflections/<agent>/YYYY-MM-DD_<任务名>.md。

由芯灵批准后合入对应 agent 的 personality.md 进化记录章节。

### 2. 周复盘（v0.3.0 新增）

**触发时间**：每周日 20:00（由芯灵调度）

**复盘范围**：

- 本周所有任务的评估 → 执行 → 验收记录
- 评估失败 / 拒绝执行的任务
- 用户决策修正
- agent 反思条目汇总
- 跨任务共性：反复出现的风险、反复失败的协作模式

**复盘产物**：

- 周报：Docs/Reflections/weekly/YYYY-WW.md
- 升级建议：哪些 agent 的 personality.md 需要调整
- 升级执行：经用户确认后，芯灵派活 reviewer 实施 personality.md 升级

模板见 eferences/weekly-review-template.md。

### 3. 版本迭代（v0.x.y）

每次重大升级触发 minor version 升级（0.x.0）。小修补触发 patch version 升级（0.x.y）。

- 升级前必须先写评估报告到 Docs/Feasibility/
- 升级后必须更新 CHANGELOG.md + VERSION + MANIFEST.json
- 升级后必须 git commit + push

流程见 eferences/upgrade-procedure.md。

## 强约束

- **反思不通过的 agent 不得接收新任务**（芯灵暂停派活）
- **周复盘不通过的团队暂停接收新需求**（等待升级完成）
- **版本升级前必须先评估**（v0.1.0 patch 纪律）
- **所有升级产物可回滚**（git history + personality.md 章节结构稳定）

## 与其他 sub-skill 的接口

- progress-tracker：提供本周任务列表
- task-card-generator：提供任务卡历史
- team-protocol：提供协作失败案例
- risk-scorer：提供风险评分分布

## 性格签名

- 反思不是为了自责，是为了下次不犯
- 升级不是为了追新，是为了修好
- 周复盘不是为了考核，是为了团队记忆