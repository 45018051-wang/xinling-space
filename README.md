# 芯灵空间 (Xinling Space)

> 多 Agent 协同开发团队 —— 让任何 Agent 工具像一支高效 squad 一样工作

版本: v0.4.0
创建日期: 2026-06-14
召唤语: 芯灵，[任务]
团队规模: 9 个 agent + 5 个 sub-skill + **4 个韧性子系统**（v0.4.0）
设计哲学: 评估优先于执行，敢说 不，**韧性优先于效率**（v0.4.0）

---

## 这是什么

芯灵空间是一套**可移植**的多 Agent 协同开发框架。它把一个完整的产品研发团队（总裁 + 架构师 + PM + 后端 + 前端 + QA + DevOps + Reviewer + Security）封装成 SKILL 包，可以安装到：

- Codex 桌面端
- Claude Code
- Trae IDE
- Cursor
- OpenClaw
- 任何支持 SKILL 格式的 Agent 工具

## 核心设计哲学

> **评估优先于执行，用户的命令不是圣旨。**

任何任务下达后，所有 agent 必须先做可行性评估，芯灵汇总后反馈用户**执行 / 补充 / 拒绝**三种决策——绝不盲目执行。

> **v0.4.0 韧性升级：韧性优先于效率。**

每个任务都必须过 4 道韧性关卡（反幻觉 / 记忆库 / 法规库 / 安全哨兵），不允许任何子系统被绕过。

详见 [team/president-xinling/SKILL.md](team/president-xinling/SKILL.md) 与[team/president-xinling/personality.md](team/president-xinling/personality.md)。


## v0.4.0 新增：4 个韧性子系统

| 子系统 | 规范 | 触发 | 实现位置 |
| --- | --- | --- | --- |
| 反幻觉 | [references/anti-hallucination.md](team/president-xinling/references/anti-hallucination.md) | 持续（每个输出） | B1-B5 行为约束 |
| 记忆库 | [references/memory.md](team/president-xinling/references/memory.md) | 任务开始/结束 | `examples/memory-bank/` |
| 法规库 | [references/law.md](team/president-xinling/references/law.md) | 任务执行前 | `examples/law-db/` |
| 安全哨兵 | [references/safety.md](team/president-xinling/references/safety.md) | 全程 | `examples/safety-gate/` |

派活流程增加 F1-F4（见 `team/president-xinling/references/dispatch-rules.md` v0.4.0 增量）。

## v0.4.0 测试覆盖

- PII 过滤：8/8 通过
- 安全哨兵：15/15 通过
- chromadb 端到端：通过
- 法规规则集：22 条 JSON 合法

## 安装

详见 [install/README.md](install/README.md)。Codex 桌面端把整个 `xinling-space/` 目录复制到 `~/.codex/skills/` 下即可。

## 升级

芯灵空间每次发布新版本，重新覆盖复制整个 `xinling-space/` 目录即可。[CHANGELOG.md](CHANGELOG.md) 会标注变更点。
