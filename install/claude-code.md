# 在 Claude Code 中安装芯灵空间

Claude Code 通过 ~/.claude/skills/ 加载 skill 目录。把芯灵空间作为 skill 包安装即可。

## 步骤

1. 定位 Claude Code skills 目录：
   - macOS / Linux：~/.claude/skills/
   - Windows：%USERPROFILE%\.claude\skills\

2. 复制：

`ash
# macOS / Linux
mkdir -p ~/.claude/skills
cp -r /path/to/芯灵空间 ~/.claude/skills/xinling-space
`

`powershell
# Windows PowerShell
New-Item -ItemType Directory -Force -Path ''C:\Users\IT\.claude\skills''
Copy-Item -LiteralPath ''C:\path\to\芯灵空间'' -Destination ''C:\Users\IT\.claude\skills\xinling-space'' -Recurse
`

3. 重启 Claude Code 会话（/exit 后重新进入）。

4. 测试：

`
芯灵，介绍一下你自己
`

## 路径差异

Claude Code 的 skill 加载规则与 Codex 略有不同：

- 每个 agent 目录直接作为独立 skill 加载，**不再需要 president-xinling 作为入口**
- 如果 Claude Code 版本不支持 cross-skill 编排，唤醒语 芯灵， 可能不会自动路由——你需要在提示词中显式说 请以 president-xinling 的身份 或者把唤醒语改成 Claude Code 支持的 slash command

## 适配建议

如果 Claude Code 不能识别中文目录名，把 芯灵空间/ 改名为 xinling-space/ 即可，所有内部路径不变。

## 验证

`
芯灵，你的团队有哪些角色？
`

预期：芯灵列出 9 个 agent 和 4 个 sub-skill。

## 限制

Claude Code 的 subagent 调度机制与 Codex 不同——多 agent 串行编排需要靠 Claude Code 自身的 Task 工具调用约定，不是芯灵 SKILL 内部行为。如果发现自动派活失效，检查 Claude Code 版本是否支持 skill 链式调用。