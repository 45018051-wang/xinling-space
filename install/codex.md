# 在 Codex 桌面端安装芯灵空间

## 方法一：作为 Codex Skill 安装（推荐）

Codex 桌面端原生支持 SKILL 格式。芯灵空间本身就是 SKILL 包，可以直接复制到 Codex 的 skills 根目录。

### 步骤

1. 定位 Codex skills 目录：
   - Windows：%USERPROFILE%\.codex\skills\
   - macOS / Linux：~/.codex/skills/

2. 把整个 芯灵空间/ 目录复制到该路径下，命名为 xinling-space：

`powershell
# Windows PowerShell
Copy-Item -LiteralPath ''C:\Users\IT\Documents\Codex\2026-06-14\new-chat-2\芯灵空间'' -Destination ''C:\Users\IT\.codex\skills\xinling-space'' -Recurse
`

`ash
# macOS / Linux
cp -r /path/to/芯灵空间 ~/.codex/skills/xinling-space
`

3. 重启 Codex 桌面端，或在会话中触发 skill 重新扫描。

4. 测试唤醒：输入 芯灵，介绍一下你的团队。

### 路径说明

- 复制后 Codex 能识别 xinling-space/team/president-xinling/SKILL.md 为入口总裁
- 所有 8 个业务 agent 和 4 个 sub-skill 自动可用
- 唤醒语 芯灵， 由 president-xinling SKILL.md 描述

## 方法二：作为 Codex Plugin 安装

如果你的 Codex 版本支持 plugin：

1. 把 芯灵空间/ 重命名为 .codex-plugin/xinling-space/
2. 在 plugin.json 中声明 skills: [ president-xinling, ...]
3. 把整个 plugin 目录放到 ~/.codex/plugins/

参考 Codex plugin 文档的具体 schema。

## 方法三：项目级 .codex 目录

把 芯灵空间/ 软链接 / 复制到当前项目的 .codex/skills/ 目录，Codex 会优先加载项目级 skill。

## 验证

安装完成后，在 Codex 中输入：

`
芯灵，介绍一下你自己和你的团队
`

预期：芯灵会自报身份、列出 9 个 agent 和 4 个 sub-skill，并问你要做什么任务。

## 升级

芯灵空间每次发布新版本，重新覆盖复制整个 xinling-space/ 目录即可。CHANGELOG.md 会标注变更点。