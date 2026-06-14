# 在 Cursor 中安装芯灵空间

Cursor 通过 .cursor/rules/ 或 .cursorrules 加载自定义规则。把芯灵空间作为规则集安装。

## 步骤

1. 在你的项目根目录下创建 .cursor/ 目录（如果不存在）。

2. 把 芯灵空间/ 复制到 .cursor/skills/xinling-space/。

`ash
mkdir -p .cursor/skills
cp -r /path/to/芯灵空间 .cursor/skills/xinling-space
`

3. 在项目根创建或修改 .cursorrules，追加：

`
# 芯灵空间入口
当用户输入以 芯灵， 开头时，按 .cursor/skills/xinling-space/team/president-xinling/SKILL.md 加载总裁人格并执行。
所有 agent 收到任务后必须先做可行性评估，参考各自 personality.md 的 可行性评估 章节。
`

4. 重启 Cursor 或重新加载窗口。

## Cursor 特殊说明

- Cursor 的 rule 加载机制比较扁平，建议把总裁 SKILL.md 的核心职责复制到 .cursorrules 顶部作为常驻规则
- 8 个业务 agent 的 SKILL.md 可作为 @file 引用： @.cursor/skills/xinling-space/team/architect/SKILL.md
- Cursor 不支持 sub-agent 自动串联，需要手动 @file 引用每个 agent 的 SKILL

## 快速集成方式

如果你只想要最基础的总裁人格：

1. 复制 芯灵空间/team/president-xinling/SKILL.md 内容到 .cursorrules
2. 复制 芯灵空间/team/president-xinling/personality.md 内容到 .cursorrules 紧接其后
3. 在 .cursorrules 顶部加注释：# 唤醒语：芯灵，[任务]
4. 测试：芯灵，介绍一下你的团队

## 完整集成方式

按上述 步骤 1-4 完整复制后，Cursor 可以：

- 识别 芯灵， 唤醒语
- 加载所有 9 个 agent 的 SKILL/personality
- 通过 @file 手动调用任意 agent
- 读取 sample-task 示例作为行为模板

## 验证

`
芯灵，介绍团队并给一个示例任务
`

预期：芯灵列出 9 个 agent，并提议一个 hello-world 级别的示例任务供你试用。

## 限制

Cursor 的 Composer / Agent 模式对中文 wake phrase 的支持取决于模型版本。如果唤醒语不生效，使用 @president-xinling 显式引用代替。