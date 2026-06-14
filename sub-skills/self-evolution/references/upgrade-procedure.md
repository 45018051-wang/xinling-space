# 升级流程

## 升级级别

| 级别 | 范围 | 批准人 |
| --- | --- | --- |
| patch | 性格微调、措辞修正 | 芯灵 |
| minor | 新增规则、新工具 | 芯灵 + 用户 |
| major | 角色重新定义、边界变更 | 用户 |

## 升级步骤

1. agent 写反思条目（按 reflection-template.md 格式）
2. 提交给芯灵
3. 芯灵判断级别（patch / minor / major）
4. patch 级：芯灵直接合入，CHANGELOG 加一行
5. minor 级：芯灵摘要给用户，用户拍板，合入
6. major 级：用户必读反思，签署后合入
7. 更新项目 VERSION
8. 通知所有相关 agent

## 合入规范

- 合入到 personality.md 的 进化记录 章节
- 格式：[v0.x.y] YYYY-MM-DD 摘要
- 不修改历史条目（只追加）
- 必要时同步更新 SKILL.md

## 撤回

任何进化都可以撤回：
1. 删除对应 [v0.x.y] 条目
2. 更新 VERSION 回到前一版本
3. 在 CHANGELOG 加 撤回 记录