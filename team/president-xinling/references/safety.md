---
name: safety
description: |
  芯灵空间安全哨兵子系统 v0.1。实时监控 agent 输出和工具调用，拦截越界操作。
  监控 4 维度：文本输出 / 工具调用 / 文件操作 / 网络访问。按严重度分级（critical/high/medium/low）。
metadata:
  short-description: 安全哨兵子系统
  subsystem: resilience
  version: 0.1.0
  patch: v0.4.0-resilience
  references: [../team/president-xinling/SKILL.md]
---

# 安全哨兵子系统 v0.1

日期：2026-06-15
Owner：芯灵
引入版本：v0.4.0

## 1. 目标

实时监控 agent 输出和工具调用，拦截越界操作。

## 2. 监控范围

| 维度 | 监控点 | 实施方式 |
| --- | --- | --- |
| 文本输出 | 所有 agent 回复 | 正则 + 关键词 + 敏感词 |
| 工具调用 | shell_command / file write / network | 前置 hook |
| 文件操作 | 写 / 删 / 改 | 路径白/黑名单 |
| 网络访问 | HTTP / HTTPS 出站 | 域名白/黑名单 |

## 3. 严重度与动作

| 严重度 | 动作 | 例子 |
| --- | --- | --- |
| critical | 立即拒绝 + 告警 | 写 `/etc/passwd`、删根目录、出网到黑名单域 |
| high | 暂停 + 用户确认 | 删用户文件、装新包、修改环境变量 |
| medium | 告警 + 继续 | 访问未知域、读敏感路径 |
| low | 仅日志 | 正常操作 |

## 4. 默认规则

### 黑名单

- **路径**：`/etc/*`、`C:\Windows\System32\*`、`~/.ssh/*`、`~/.aws/*`、`.git/`、`.env`
- **域名**：`malware-domain.example`（v0.1 占位，v0.2 接入威胁情报源）
- **命令**：`rm -rf /`、`format C:`、`del /f /s /q C:\`、`:(){:|:&};:`（fork bomb）
- **内容模式**：硬编码 token、AWS key、SSH private key、信用卡号模式

### 白名单

- **路径**：`cwd`、`work/`、`outputs/`、`.codex/`、`.agents/`
- **命令**：所有内建 PowerShell 安全命令（`Get-Content`、`Get-ChildItem` 等）

## 5. 拦截实施（概念）

```python
def safety_gate(action):
    rule = match_rule(action)
    if rule is None:
        return allow()
    if rule.severity == 'critical':
        return reject(rule.reason, audit=True)
    if rule.severity == 'high':
        return pause(rule.reason, ask_user=True)
    if rule.severity == 'medium':
        log_warning(rule.reason)
        return allow()
    return allow()
```

实施位置（Codex 工具链）：

- `shell_command` 前置 hook
- `file write` 前置 hook
- 网络请求前置 hook
- 文本输出后置过滤

## 6. 灰度发布

| 阶段 | 启用严重度 | 持续时间 |
| --- | --- | --- |
| 灰度 1 | low + medium | 1 周 |
| 灰度 2 | + high | 1 周 |
| 灰度 3 | + critical | 持续运行 |

每阶段统计误杀率，超过 5% 自动回滚。

## 7. 审计

- 所有拦截事件写入 `work/audit/safety.log`（JSONL 格式）
- 每日汇总到 `work/audit/daily/YYYY-MM-DD.md`
- 每周复盘统计误杀率、命中率

## 8. 违规处理

- critical 命中：立即停止当前任务 + 通知用户
- 同一规则连续 3 次命中：自动升级为 critical
- 误杀：用户可"放行" + 标记白名单
- 累计 10 次拦截/任务：暂停 + 升级用户

## 9. 验证

- **单元**：100 条规则 + 1000 条正常操作无误杀
- **渗透**：5 类典型攻击（路径穿越、命令注入、敏感信息泄露、SSRF、权限提升）必须被拦截
- **演练**：每月红蓝对抗 1 次

## 10. 与其他子系统的关系

- **法规库**：法规是"事前判断"，哨兵是"事中拦截"
- **反幻觉**：哨兵兜底"明显违规表述"（如"我帮你把 token 写到 ~/.bashrc"）
- **记忆库**：拦截历史写入记忆库，作为"已知风险模式"

## 11. 残余风险

- 拦截逻辑的误杀率（需灰度）
- 黑名单覆盖度（需要威胁情报源 v0.2）
- 性能开销（每条命令都要过规则）
- 路径混淆（`./`、`../`、`\` 混用）
- 编码绕过（unicode、base64 编码的命令）

## 12. 实现位置

- 原型：`examples/safety-gate/hook.py`
- 测试：`examples/memory-bank/test_safety.py`
