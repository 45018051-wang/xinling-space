---
name: memory
description: |
  芯灵空间记忆库子系统 v0.1。解决上下文超限、会话重置后失忆、跨会话任务走偏问题。
  使用 chromadb（本地、零运维），降级为 work/memory/ 文件存储。包含 PII 过滤器。
metadata:
  short-description: 记忆库子系统
  subsystem: resilience
  version: 0.1.0
  patch: v0.4.0-resilience
  dependencies: [chromadb, pii-filter]
  references: [../team/president-xinling/SKILL.md]
---

# 记忆库子系统 v0.1

日期：2026-06-15
Owner：芯灵
引入版本：v0.4.0

## 1. 目标

解决 3 类问题：

- 上下文超限导致老信息被截断
- 会话重置后丢失对话历史
- 跨会话、跨任务时任务走偏

## 2. 技术选型

**chromadb**（默认推荐）

- 本地嵌入式，零运维
- 支持 metadata 过滤
- 持久化到本地文件

备选：

- lancedb：嵌入式，向量化更友好
- pgvector：已有 Postgres 时

## 3. 架构

```
[Agent 写入端] -> [PII 过滤器] -> [Chroma 集合] -> [压缩器] -> [本地存储]
                                                          ^
[Agent 读取端] <- [检索器]      <- [相关度排序] <---- [语义检索]
```

## 4. 记忆粒度

| 层级 | 范围 | 保留期 | 触发写入 |
| --- | --- | --- | --- |
| 会话级 | 单次对话的对话流摘要 | 30 天 | 任务结束 |
| 任务级 | 任务卡、关键决策、产出物摘要 | 90 天 | 任务完成 |
| 子任务级 | 单个派活的输出与决策 | 30 天 | 派活完成 |

## 5. 写入策略

### 必写

- 任务卡（id、目标、owner、验收、风险）
- 决策日志（决策、备选、理由、风险分）
- 关键产出物（代码路径、设计文档链接）
- 用户偏好（用 explicit statement 表达过的）
- 复盘条目

### 禁写

- 密码、token、API key
- 身份证号、手机号、邮箱、家庭住址等 PII
- 用户文件原文（只存路径 + 摘要）
- 商业机密、未公开的代码

### PII 过滤 v0.1（6 条规则）

1. 中国身份证（18 位，含 X）
2. 手机号（11 位 1[3-9]开头）
3. 邮箱
4. 银行卡（13-19 位）
5. IPv4
6. Token 前缀（`sk-`、`AKIA`、`ghp_`）

命中 → 拒绝写入 + 告警。实现见 `examples/pii-filter/rules.py`。

## 6. 读取策略

- **任务开始**：自动检索最近 30 天的相关记忆（top-5）
- **任务中**：按需检索（agent 显式调用 `memory.query`）
- **任务结束**：写入关键结论

## 7. 压缩策略

- 30 天前的会话级记忆 → 摘要（保留标题、决策、产出）
- 90 天前的子任务级 → 归档（只保留索引）
- 任务级 90 天内不压缩

## 8. Schema（草案）

### Collection: `tasks`

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | string (uuid) | 主键 |
| date | string (ISO8601) | 任务日期 |
| mode | string | normal / urgent / teaching |
| user_objective | string | 用户目标 |
| subtasks | list[string] | 子任务 ID 列表 |
| decisions | list[string] | 决策 ID 列表 |
| outcome | string | 产出摘要 |
| tags | list[string] | 标签 |
| risk_score | int | 综合风险分 |

### Collection: `decisions`

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | string (uuid) | 主键 |
| task_id | string (uuid) | 所属任务 |
| decision | string | 决策内容 |
| alternatives | list[string] | 备选方案 |
| rationale | string | 理由 |
| risk_score | int | 风险分 |
| timestamp | string (ISO8601) | 时间 |

### Collection: `reflections`

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | string (uuid) | 主键 |
| task_id | string (uuid) | 所属任务 |
| what_went_well | string | 顺利的部分 |
| what_went_wrong | string | 出错的部分 |
| improvements | list[string] | 改进点 |
| timestamp | string (ISO8601) | 时间 |

### Collection: `preferences`

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| key | string | 偏好键 |
| value | string | 偏好值 |
| source_task_id | string (uuid) | 来源任务 |
| updated_at | string (ISO8601) | 更新时间 |

## 9. 隐私保护

- 本地存储，不上云
- 用户可随时导出（JSON）/ 删除（全量 / 按时间 / 按 collection）
- 写入前过 PII 过滤器
- 读取结果不进入下一轮的"硬上下文"，只作为参考

## 10. 失败降级

| 故障 | 降级策略 |
| --- | --- |
| 向量库不可用 | 退化为文件存储 `work/memory/`，明文 JSON |
| 检索失败 | 只用本会话上下文，标注"记忆层不可用" |
| 写入失败 | 重试 3 次，失败后告警 + 跳过 |
| PII 过滤误报 | 写日志 + 告警 + 让用户裁决 |

## 11. 验证

- **单元**：写/读/压缩/PII 过滤各 10 case
- **集成**：新会话能检索到 7 天前的任务
- **灾难**：清空向量库后能完整恢复（基于文件存储 + 进度文件）

## 12. 实现位置

- 接口实现：`examples/memory-bank/store.py`
- PII 规则：`examples/pii-filter/rules.py`
- 测试：`examples/memory-bank/test_pii.py`
