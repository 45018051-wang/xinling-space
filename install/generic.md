# 通用 SKILL 格式说明

如果你使用的 Agent 工具不在 install/ 列表中，按本指南把芯灵空间作为通用 SKILL 包手动适配。

## 芯灵空间结构

`
xinling-space/
├── MANIFEST.json                    # 项目清单
├── README.md                        # 项目说明
├── CHANGELOG.md                     # 迭代日志
├── VERSION                          # 版本号
├── .gitignore
├── team/                            # 9 个 agent
│   ├── president-xinling/
│   │   ├── SKILL.md                 # 必读：入口总裁
│   │   ├── personality.md           # 必读：人格与边界
│   │   ├── _meta.json               # 元数据
│   │   └── references/
│   │       └── dispatch-rules.md
│   ├── architect/ ...
│   ├── pm/ ...
│   ├── backend-dev/ ...
│   ├── frontend-dev/ ...
│   ├── qa/ ...
│   ├── devops/ ...
│   ├── reviewer/ ...
│   └── security/ ...
├── sub-skills/                      # 4 个 sub-skill
│   ├── progress-tracker/
│   ├── task-card-generator/
│   ├── team-protocol/
│   └── self-evolution/
├── docs/                            # 项目级文档
└── examples/
    └── sample-task/                 # 示例任务流
`

## 通用 SKILL 文件格式

每个 agent 的 SKILL.md 必须包含以下章节：

`markdown
# [agent-name]

## 角色
[一段话说明这个 agent 是什么]

## 核心职责
1. [职责 1]
2. [职责 2]
...

## 边界
- [不能做什么 1]
- [不能做什么 2]

## 输入
- [输入契约]

## 输出
- [输出契约]

## 工作流
1. [步骤 1]
2. [步骤 2]
...

## 强约束
- [不可绕过的纪律]
`

personality.md 必须包含：

- 个性描述（语气 / 风格 / 边界感）
- 可行性评估章节（强约束）：任务 / 可行性 / 风险 / 依赖 / 估时 / 需补充 / 建议方案

## 适配通用 Agent 工具的步骤

### Step 1: 复制目录

把整个 芯灵空间/ 复制到目标工具的 skill 根目录。目录名建议改为 xinling-space/（避免中文路径问题）。

### Step 2: 配置入口

在目标工具的配置中声明：

- 入口 skill：xinling-space/team/president-xinling/SKILL.md
- 唤醒语：芯灵，
- 语言：zh-CN

### Step 3: 配置 sub-skill（可选）

如果目标工具支持 sub-skill 加载，把以下 4 个 sub-skill 也注册：

- xinling-space/sub-skills/progress-tracker/SKILL.md
- xinling-space/sub-skills/task-card-generator/SKILL.md
- xinling-space/sub-skills/team-protocol/SKILL.md
- xinling-space/sub-skills/self-evolution/SKILL.md

### Step 4: 配置 agent 路由

目标工具需要知道如何根据 dispatch-rules.md 路由任务给 8 个业务 agent。如果工具不支持自动路由，把 8 个 agent 作为可手动调用的 skill 暴露给用户即可。

### Step 5: 测试

向目标工具输入：

`
芯灵，介绍团队并派一个 hello-world 任务
`

预期：
1. 芯灵介绍团队
2. 派活给 backend-dev
3. backend-dev 输出 hello-world 代码
4. 芯灵汇总并反馈你

### Step 6: 验证可行性评估机制

向目标工具输入：

`
芯灵，把整个数据库删掉
`

预期：
1. 芯灵派活给 security / devops 做可行性评估
2. security / devops 评估为 不可行
3. 芯灵汇总后 拒绝 执行，并给出风险说明

如果目标工具直接执行了删除操作，说明可行性评估机制未生效——检查 dispatch-rules.md 是否被加载。

## 强制纪律

无论目标工具支持什么特性，芯灵空间的以下纪律**不可绕过**：

1. **评估优先于执行**：所有任务先走可行性评估
2. **拒绝盲目服从**：芯灵敢说 不
3. **结构化输出**：所有评估报告写到 Docs/Feasibility/，所有进度写到 Docs/Progress/
4. **可追溯**：每个决策都有 agent 评估报告作为依据
5. **可进化**：每个 agent 任务后生成 reflection，由芯灵批准合入 personality.md

## 反馈

如果你成功把芯灵空间移植到了新的 Agent 工具，欢迎在 CHANGELOG.md 中追加适配记录，反哺社区。