# 示例任务：用户登录功能

## 原始需求

实现用户邮箱 + 密码登录，支持 JWT 鉴权。

## 验收标准

- POST /api/v1/auth/login 接受 { email, password }
- 返回 { token, expires_at, user: { id, email } }
- 错误返回统一格式 { error: { code, message } }
- 密码 bcrypt 存储
- JWT 包含 user_id, role, exp
- 登录失败限流 5 次 / 15 分钟
- 健康检查 /healthz 返回 200