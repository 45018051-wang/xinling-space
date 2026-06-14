# 芯灵空间 - 迭代日志

## [0.3.0] - 2026-06-15

### 新增

- **GitHub Actions 自动 lint**（.github/workflows/lint.yml）
  - SKILL.md frontmatter 校验
  - JSON 文件合法性校验
  - 敏感信息模式扫描（ghp_/AKIA/xoxb 等）
  - 文件数下限校验
- **GitHub Actions 自动 release**（.github/workflows/release.yml）
  - tag 触发，与 VERSION 文件一致性校验
  - 自动生成 GitHub Release
- **风险评估 sub-skill**（sub-skills/risk-scorer/）
  - SKILL.md：5 维度风险评分定义（技术/业务/安全/运维/时间）
  - templates/risk-report.md：标准风险报告模板
  - **强约束**：风险分 > 7 必须由芯灵复议才能进入执行队列
- **周复盘机制**（sub-skills/self-evolution/）
  - SKILL.md 升级：每周日 20:00 触发周复盘
  - references/weekly-review-template.md：周复盘标准模板
  - 复盘产物：升级到对应 agent 的 personality.md

### 变更

- **总裁套件 v0.3.0**（team/president-xinling/）
  - SKILL.md：模式切换（normal / urgent / teaching）+ 风险评分集成
  - personality.md：模式行为准则 + 风险分 口头禅
  - _meta.json：modes / risk_scorer / version 0.3.0
  - references/dispatch-rules.md：模式路由 + 风险等级路由 + 四段式流程
- **任务卡模板升级**（sub-skills/task-card-generator/templates/task-card.md）
  - 新增 风险等级、回滚预案、SLA、风险评估引用 四个必填字段
  - 回滚预案分等级勾选
  - 高风险任务必须含 Security 签字
- **v0.3.0 评估报告归档**（docs/Feasibility/2026-06-14_xinling_v030.md）

### 决策

- 模式切换语法：芯灵，[模式]，[任务]，默认 normal
- 事故关键词（down/outage/故障/告警/事故）自动触发 urgent 模式
- 风险分阈值：≤ 2 极低，3-4 低，5-7 中，8-9 高，10 极高
- 周复盘节奏：每周日 20:00，由芯灵调度

### 已知限制

- 模式切换需要用户显式指定或芯灵检测事故关键词；普通任务仍按 normal 走
- GitHub Actions 使用免费 2000 分钟/月配额；CI 频繁跑可能耗尽
- 风险评分由 risk-scorer 主观打分；后续可接入自动化扫描

## [0.2.0] - 2026-06-14

### 新增

- install/ 目录：跨工具适配文档
- MANIFEST.json：项目清单
- .gitignore：覆盖敏感凭据
- Docs/Feasibility/：评估报告结构化目录
- 评估归档示例报告（sample + github sync）

### 变更

- 总裁套件路径更新：v0.2.0 patch 标注
- README / CHANGELOG 升级

### 决策

- 评估报告归档路径：Docs/Feasibility/YYYY-MM-DD_<任务名>.md

## [0.1.0] - 2026-06-14

### 新增

- 9 个 agent skill 套件
- 4 个 sub-skill
- 自我进化机制
- 项目级 README / CHANGELOG / VERSION
- 派活规则 + 任务卡 + 进度文件模板
- sample-task 示例

### patch（v0.1.0 中途追加）

- **可行性评估反馈机制**：所有 agent 收到任务后必须先做可行性评估
- dispatch-rules.md 增加 评估节点 强约束
- 芯灵 SKILL.md 增加 可行性评估汇总 职责
- 评估未通过的三种处置：不可行 → 拒绝 / 部分可行 → 补充 / 完全可行 → 执行