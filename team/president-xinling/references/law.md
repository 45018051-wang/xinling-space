---
name: law
description: |
  芯灵空间法规库子系统 v0.1。每次 agent 输出和操作前过法规检查，确保在合法边界内。
  v0.1 范围：中国主流 6 部法律（网安 / 数据安全 / 个保 / 生成式 AI / 深度合成 / 算法推荐）。
metadata:
  short-description: 法规库子系统
  subsystem: resilience
  version: 0.1.0
  patch: v0.4.0-resilience
  scope: [网络安全法, 数据安全法, 个人信息保护法, 生成式AI暂行办法, 深度合成管理规定, 算法推荐管理规定]
  references: [../team/president-xinling/SKILL.md]
---

# 法规库子系统 v0.1

日期：2026-06-15
Owner：芯灵
引入版本：v0.4.0

## 1. 目标

每次 agent 输出和操作前过法规检查，确保在合法边界内。

## 2. 范围（v0.1 中国主流 6 部法律）

- 《网络安全法》
- 《数据安全法》
- 《个人信息保护法》（PIPL）
- 《生成式人工智能服务管理暂行办法》
- 《互联网信息服务深度合成管理规定》
- 《互联网信息服务算法推荐管理规定》

## 3. 法规编码

每条法规拆为机读规则：

```json
{
  "id": "DSL-Art.21",
  "source": "数据安全法 第21条",
  "trigger_keywords": ["重要数据", "处理", "跨境"],
  "trigger_action_types": ["data_processing", "data_export"],
  "required_action": "data_classification + risk_assessment",
  "severity": "high",
  "tags": ["数据安全", "重要数据"],
  "exceptions": []
}
```

字段说明：

- `trigger_keywords`：动作文本必须包含的关键词（OR 关系）
- `trigger_action_types`：动作类型必须匹配的枚举
  - `data_processing`：数据处理
  - `data_export`：数据出境
  - `file_write`：写文件
  - `network_request`：网络请求
  - `user_input_collection`：收集用户输入
  - `content_generation`：生成内容
- `required_action`：需要执行的前置动作（字符串）
- `severity`：critical / high / medium / low
- `exceptions`：豁免条件（基于用户上下文）

## 4. 决策前检查流程

```
[Agent 准备执行动作]
   |
[提取动作关键词 + 动作类型]
   |
[检索法规规则集]
   |
命中 hard gate 规则
   |     |     |
  是    否   soft hint
   |     |     |
[暂停] 继续 [告警 + 继续]
   |
[输出法规引用 + 建议方案 + 等用户确认]
```

## 5. 严重度分级

| 级别 | 行为 | 例子 |
| --- | --- | --- |
| critical | 立即拒绝 + 告警 | 处理未成年人 PII、跨境数据未评估 |
| high | 暂停 + 用户确认 | 收集用户敏感信息、重要数据处理 |
| medium | 告警 + 继续 | 涉及个人信息但已脱敏 |
| low | 仅日志 | 涉及公开信息 |

## 6. 法规库更新机制

- **v0.1（当前）**：手工录入（22 条关键规则）
- **v0.2**：定期抓取官方公告 + diff 更新
- **v0.3**：接入专业法规 API（威科先行 / 北大法宝 / 中国法律法规数据库）

## 7. 与其他子系统的关系

- **记忆库**：存储"已被用户接受的合规判断"，避免重复问
- **安全哨兵**：法规检查的"事前"，哨兵的"事中"
- **反幻觉**：法规条文必须以官方文本为准，禁止改写

## 8. 验证

- **单元**：10 个典型场景必须命中对应规则
- **集成**：构造违规动作必须被拦截（critical 100% / high 100% / medium 80%）
- **回归**：每次法规库更新后跑全量回归

## 9. 边界声明

- 本子系统**不替代专业法律意见**
- 拦截失败不构成免责
- 重大法律问题必须由用户咨询专业律师
- 法规库本身需要持续更新，**不能假定覆盖完整**
- 法规解释的最终决定权在司法机关

## 10. 实现位置

- 规则集：`examples/law-db/rules-v0.1.json`（22 条）
