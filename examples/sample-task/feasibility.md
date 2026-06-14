# 示例任务可行性评估：用户登录功能

> v0.2.0 更新：本文件路径统一指向 Docs/Feasibility/，作为 sample-task 的标准可行性评估报告示例。
> 完整模板见 Docs/Feasibility/TEMPLATE.md。

---

## 元信息

| 字段 | 值 |
| --- | --- |
| 任务 ID | 2026-06-14-sample-001 |
| 任务名称 | sample-task-user-login |
| 总裁 | 芯灵 |
| 参与评估 agent | pm, architect, backend-dev, frontend-dev, qa, reviewer, security, devops |

## 原始任务

见 task.md（实现用户登录功能：邮箱 + 密码 + JWT 鉴权）

## 各 agent 评估

### [pm] tc-001

- 可行性：✅ 完全可行
- 估时：2-4 小时
- 风险：低

### [architect] tc-002

- 可行性：✅ 完全可行
- 选型：bcrypt + JWT (HS256) / RS256
- 风险：中（密钥管理）

### [backend-dev] tc-003

- 可行性：✅ 完全可行
- 估时：1-2 天
- 风险：中（限流、并发、密钥读取）

### [frontend-dev] tc-004

- 可行性：✅ 完全可行
- 估时：1 天
- 风险：低

### [qa] tc-005

- 可行性：✅ 完全可行
- 覆盖目标：单元 90% / 集成 100% / E2E 关键路径
- 估时：1-2 天

### [reviewer] tc-006

- 可行性：✅ 完全可行
- 估时：1-2 小时

### [security] tc-007

- 可行性：✅ 完全可行
- 重点：SQL 注入、密码哈希、限流、密钥管理
- 估时：4-8 小时

### [devops] tc-008

- 可行性：⚠️ 部分可行
- 阻塞：密钥管理方案需用户决策（Vault / KMS / 环境变量）
- 估时：4-8 小时（方案确定后）

## 芯灵汇总判断

- 整体可行性：⚠️ 部分可行
- 关键阻塞：密钥管理方案
- 风险等级：中
- 建议决策：补充密钥管理方案后再执行

## 给用户的问题

请确认密钥管理方案：

- A. HashiCorp Vault（推荐）
- B. AWS KMS / 阿里云 KMS
- C. 环境变量 + 加密文件（不推荐生产用）

## v0.2.0 归档路径

实际 v0.2.0 项目中，本评估报告会归档到：

`
Docs/Feasibility/2026-06-14_sample_task_user_login.md
`

并同步追加一行到 Docs/Feasibility/INDEX.md。