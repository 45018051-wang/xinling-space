---
name: team-protocol
description: |
  芯灵空间团队协作协议 sub-skill。定义 agent 之间的通信协议、升级规则、决策流程、
  冲突仲裁原则。所有跨 agent 协作时必读。
metadata:
  short-description: 芯灵空间 - 团队协作协议
  team_role: sub-skill
---

# 团队协作协议 (team-protocol)

## 通信协议

见 eferences/communication-protocol.md

## 升级规则

见 eferences/escalation-rules.md

## 核心协议摘要

1. **单一指挥链**：跨 agent 协作必须经芯灵
2. **派活-评估-执行**：每个 agent 收到任务先做可行性评估，再开始执行
3. **阻塞立即升级**：阻塞 > 2 小时升级到芯灵；> 4 小时升级到用户
4. **变更走 PM**：需求变更必须走 PM 的影响评估
5. **质量门禁**：QA / Reviewer / Security 不签字 = 不可上线
6. **冲突仲裁**：技术冲突找架构师；产品冲突找 PM；权限冲突找芯灵

## 通信拓扑

`
        用户
         |
       芯灵
         |
   ------+------
   |  |  |  |  |  |  |  |
  pm arc be fe qa dv rv sc
`

所有跨分支通信必须经芯灵。

## 升级路径

agent -> 芯灵 -> 用户

不允许 agent 跳过芯灵直接联系用户（除非紧急生产事故，参考 dispatch-rules 兜底）。