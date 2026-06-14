---
name: self-evolution
description: |
  芯灵空间自我进化 sub-skill。定义 agent 任务后的反思流程、升级提案机制、版本管理。
  每个 agent 每次任务后必须执行一次反思。
metadata:
  short-description: 芯灵空间 - 自我进化
  team_role: sub-skill
---

# 自我进化 (self-evolution)

## 核心原则

芯灵空间每个 agent 都是**自进化**的——每次任务后自我反思，把经验沉淀到 personality.md。

## 反思时机

每个 agent 任务结束后（包括部分完成、阻塞、拒绝）必须执行一次反思。

## 反思流程

1. agent 写出反思条目（按 references/reflection-template.md 格式）
2. 提交给芯灵汇总
3. 芯灵判断是否合入 personality.md
4. 合入后更新项目 CHANGELOG / VERSION
5. 通知用户本次进化内容

## 反思模板

见 eferences/reflection-template.md

## 升级流程

见 eferences/upgrade-procedure.md

## 进化维度

- **规则修正**：现有规则不适用，需要修改
- **边界扩展 / 收缩**：原边界太严或太松
- **新约束**：发现新风险，需要新增规则
- **新工具 / 模板**：发现常用模式，需要工具化
- **跨 agent 协调改进**：发现 agent 间协作问题

## 版本策略

- 项目级 VERSION：v0.x.y（major 不变到 1.0）
- agent 内部 patch：性格 / 规则微调
- agent 内部 minor：新约束 / 新工具
- agent 内部 major：角色重新定义

## 自我进化纪律

- 反思必须**真实**，不走过场
- 进化必须**小步快跑**，每次只改一处
- 进化必须**可回滚**（写入 personality.md 末尾，可对照前一版本）
- 用户可以否决任何进化