# 芯灵空间 - 迭代日志

## [0.4.0] - 2026-06-15

### 新增

- **韧性升级 - 4 个新子系统**（team/president-xinling/references/）
  - `anti-hallucination.md`：反幻觉协议 v0.1，B1-B5 行为约束，6 类违规处理
  - `memory.md`：记忆库子系统 v0.1，chromadb + 4 层粒度（会话/任务/子任务/30/90 天）
  - `law.md`：法规库子系统 v0.1，6 部中国法律 + 22 条机读规则 + hard gate
  - `safety.md`：安全哨兵子系统 v0.1，4 维监控 + 4 级严重度 + 灰度发布
- **examples/ 子系统实现**（v0.4.0 新增 4 个目录）
  - `examples/pii-filter/rules.py`：PII 过滤器 6 条规则实现
  - `examples/safety-gate/hook.py`：安全哨兵 hook 原型（路径/命令/Token 黑名单）
  - `examples/memory-bank/store.py`：chromadb 适配 + 文件降级
  - `examples/law-db/rules-v0.1.json`：22 条法规规则集
  - `examples/memory-bank/test_pii.py`：PII 过滤单测（8 用例）
  - `examples/memory-bank/test_safety.py`：安全哨兵单测（15 用例）
- **派活规则 F1-F4 增量**（references/dispatch-rules.md）
  - F1：反幻觉复核
  - F2：记忆层读写（任务开始/结束）
  - F3：法规检查（任务执行前）
  - F4：哨兵拦截（全程）
- **任务卡 v0.4 增量字段**：反幻觉 / 法规检查 / 哨兵监控 / 记忆层
- **韧性审计目录**：`work/audit/{safety,law,memory,hallucination}.log`
- **故障降级表**：4 个子系统分别有降级策略 + 4 个同时故障降级为"裸跑"模式

### 变更

- **总裁套件 v0.4.0**（team/president-xinling/）
  - `SKILL.md`：完全重写，保留 v0.3.0 元素（模式、patch、install、manifest），把 4 子系统作为主体结构
  - `personality.md`：v0.4.0 patch 段（韧性优先 + 4 关卡流程口头禅）
  - `_meta.json`：新增 `resilience_subsystems` 字段
  - `references/dispatch-rules.md`：追加 v0.4.0 韧性升级段（F1-F4 + 任务收尾清单 + 升级触发）
- **VERSION** / **MANIFEST.json** / **README.md** 升级到 v0.4.0
- **MANIFEST.json**：新增 `resilience_subsystems` 字段 + `resilience_audit_dir`

### 决策

- 韧性升级方式：4 个子系统作为 references/ 子规范，不破坏现有 SKILL 结构
- 向量库选型：chromadb（默认）/ lancedb / pgvector
- 法规范围：v0.1 限于中国 6 部主流法律（不扩大）
- 法规检查粒度：hard gate（命中即拦截）
- 哨兵拦截粒度：文本 + 工具调用（v0.4.0 范围）
- 哨兵严重度默认：critical 拒绝 / high 暂停 / medium 告警 / low 仅日志
- PII 过滤 v0.1：6 条规则（身份证/手机/邮箱/银行卡/IPv4/Token 前缀）
- 哨兵灰度：3 阶段（low+medium -> +high -> +critical），每阶段 1 周，误杀率 > 5% 自动回滚
- 反幻觉下沉：所有 9 个 agent，不确定时声明 + 给可能区间

### 已知限制

- 法规库 v0.1 手工录入 22 条；v0.2 接入专业 API（威科先行 / 北大法宝）
- 哨兵黑名单域名 v0.1 占位；v0.2 接入威胁情报源
- chromadb 在 Windows 首次 import 慢（onnxruntime 初始化）
- 韧性检查依赖 LLM agent 自觉执行 + 哨兵兜底；B5 复核是软约束
- 法规条文机读化准确度依赖手工录入质量

### 测试覆盖

- PII 过滤单测：8/8 通过
- 安全哨兵单测：15/15 通过
- chromadb 端到端 smoke：通过
- 法规规则集：22 条 JSON 合法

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
