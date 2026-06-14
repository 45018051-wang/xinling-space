# 芯灵空间 - 安装总览

芯灵空间是一个**可移植的多 Agent 协同开发框架**。一次安装，全局可用——芯灵会成为你该 Agent 工具的常驻总裁。

## 核心特性

- **统一入口**：所有工具中通过 芯灵，[任务] 唤醒总裁
- **强约束纪律**：任何任务先走 派活 → 评估 → 汇总 → 反馈，再决定是否执行
- **结构化输出**：任务卡、进度文件、可行性报告全部落到约定目录
- **可移植**：项目本身是纯 Markdown + JSON，无运行时依赖

## 快速选择

| 工具 | 文档 | 难度 | 备注 |
| --- | --- | --- | --- |
| **Codex 桌面端** | [codex.md](codex.md) | ⭐ | 当前原生环境，推荐 |
| Claude Code | [claude-code.md](claude-code.md) | ⭐ | Anthropic CLI |
| Trae | [trae.md](trae.md) | ⭐⭐ | 字节跳动 IDE |
| OpenClaw | [openclaw.md](openclaw.md) | ⭐⭐ | 需确认版本兼容 |
| Cursor | [cursor.md](cursor.md) | ⭐⭐ | IDE 集成 |
| 通用 SKILL 格式 | [generic.md](generic.md) | ⭐ | 自定义工具参考 |

## 通用流程

1. 选定目标工具，进入对应安装文档
2. 把 芯灵空间/ 目录复制到目标工具的 SKILL 根目录
3. 重启 / 重新加载 Agent 工具
4. 用唤醒语测试：芯灵，介绍一下你自己
5. 芯灵应该自报身份、汇报团队结构、并询问你的第一个任务

## 项目清单

参考 [MANIFEST.json](../MANIFEST.json) 查看完整 agent 列表、sub-skill 列表和兼容性要求。