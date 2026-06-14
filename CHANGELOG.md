# 芯灵空间 - 迭代日志

## [0.2.0] - 2026-06-14

### 新增

- install/ 目录：跨工具适配文档
  - install/README.md —— 安装总览
  - install/codex.md —— Codex 桌面端
  - install/claude-code.md —— Claude Code
  - install/trae.md —— Trae IDE
  - install/cursor.md —— Cursor
  - install/openclaw.md —— OpenClaw
  - install/generic.md —— 通用 SKILL 格式
- MANIFEST.json：项目清单（agent / sub-skill 列表、版本、兼容性、可见性）
- .gitignore：覆盖 .env / *.key / *.token / credentials.json 等敏感信息
- Docs/Feasibility/：评估报告结构化目录
  - Docs/Feasibility/README.md —— 目录使用说明
  - Docs/Feasibility/TEMPLATE.md —— 标准评估报告模板（含 8 个 agent 评估章节）
  - Docs/Feasibility/INDEX.md —— 评估记录索引
  - Docs/Feasibility/2026-06-14_sample_task_hello_world.md —— sample 任务评估（演示）
  - Docs/Feasibility/2026-06-14_xinling_v020_github.md —— v0.2.0 GitHub 同步任务评估

### 变更

- 总裁套件路径更新（	eam/president-xinling/）：
  - SKILL.md：v0.2.0 patch 标注 + install/ 引用
  - personality.md：v0.2.0 进化记录 + Docs/Feasibility/ 路径统一
  - eferences/dispatch-rules.md：评估报告路径统一指向 Docs/Feasibility/，新增跨工具适配章节
  - _meta.json：version=0.2.0 + 新增 feasibility_report_path / install / manifest 字段
- README.md：v0.2.0 + 跨工具安装说明 + 文件结构更新
- sample-task：feasibility.md 升级到 v0.2.0 模板风格，路径指向 Docs/Feasibility/

### 决策

- 项目结构化、版本化、可导出：MANIFEST.json + VERSION + CHANGELOG + .gitignore 四件套
- 评估报告归档路径：Docs/Feasibility/YYYY-MM-DD_<任务名>.md（区别于进度文件 Docs/Progress/）
- 跨工具安装方式：把 芯灵空间/ 整体作为 SKILL 包复制到目标工具的 skills 根目录

### 已知限制

- 跨 Agent 工具的 subagent 调度机制由各工具原生决定；芯灵空间的 派活逻辑 是 SKILL 内部约定，不是平台级 fork
- 中文目录名 芯灵空间/ 在某些工具（Trae / Cursor 旧版）可能有兼容问题；推荐改名为 xinling-space/，所有内部路径不变
- GitHub 同步任务（v0.2.0）需要用户提供 PAT / SSH key / 手动 remote URL 才能完成——已记录在 Docs/Feasibility/2026-06-14_xinling_v020_github.md

## [0.1.0] - 2026-06-14

### 新增

- 9 个 agent skill 套件：president-xinling, architect, pm, backend-dev, frontend-dev, qa, devops, reviewer, security
- 4 个 sub-skill：progress-tracker, task-card-generator, team-protocol, self-evolution
- 自我进化机制：每个 agent 任务后生成反思条目，由芯灵批准后合入 personality.md
- 项目级 README / CHANGELOG / VERSION
- 派活规则（team/president-xinling/references/dispatch-rules.md）
- 任务卡模板 + 进度文件模板
- 一个完整的 sample-task 示例

### 决策

- 总裁名 芯灵——唤醒语 芯灵，[任务]
- 总裁支持自动派活（按 dispatch-rules 路由）
- 沟通语言：中文
- 团队结构：cross-functional squad + 单一指挥链
- 加 security agent（独立于 devops）

### patch（v0.1.0 中途追加）

- **可行性评估反馈机制（核心设计哲学）**：所有 agent 收到任务后必须先做可行性评估，不直接执行
  - 每个 agent 在 personality.md 中加入 可行性评估 强约束章节，使用统一报告格式（任务 / 可行性 / 风险 / 依赖 / 估时 / 需补充 / 建议方案）
  - dispatch-rules.md 增加 评估节点 强约束：派活 → 评估 → 汇总 → 反馈，三段式不可跳过
  - 芯灵 SKILL.md 增加 可行性评估汇总 职责 + 派活流程图更新
  - 芯灵 personality.md 增加 敢于说不 + 我先汇总再决定 性格准则
  - 评估未通过的三种处置：不可行 → 拒绝 / 部分可行 → 补充建议 / 完全可行 → 执行
  - 评估汇总报告写到 Docs/Feasibility/YYYY-MM-DD_<任务名>.md
  - sample-task 增加 feasibility.md 示例，展示完整评估反馈流程

### 已知限制

- 跨 Codex 会话的进度连续性需要靠 Docs/Progress/ 进度文件维系
- 当前 Codex 桌面端的 subagent 调度仍由用户在主会话中触发；自动派活是芯灵 SKILL 内部行为，不是平台级 sub-agent fork
- 可行性评估机制依赖芯灵严格执行调度纪律；用户跳过评估直接下令时，芯灵应以 可行性未知 为由提示风险，不假装做过评估