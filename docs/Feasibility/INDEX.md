# 可行性评估记录索引

按时间倒序排列。每条记录链接到对应的评估报告。

## 索引表

| 日期 | 任务 ID | 任务名 | 决策 | 报告 |
| --- | --- | --- | --- | --- |
| 2026-06-14 | 001 | sample-task-hello-world | ✅ 执行 | [2026-06-14_sample_task_hello_world.md](2026-06-14_sample_task_hello_world.md) |
| 2026-06-14 | 002 | xinling-v020-github-sync | ⚠️ 阻塞 | [2026-06-14_xinling_v020_github.md](2026-06-14_xinling_v020_github.md) |

## 决策统计

- ✅ 执行：1
- ⚠️ 阻塞/补充：1
- ❌ 拒绝：0

## 按 agent 筛选

### security 拒绝/补正记录

- 无

### devops 阻塞记录

- 2026-06-14 xinling-v020-github-sync：缺 GitHub PAT/SSH key，阻塞同步任务

## 按决策类型筛选

### 拒绝执行（0）

无。

### 阻塞等待用户决策（1）

- xinling-v020-github-sync：等待用户提供 PAT 或手动配置 SSH

### 已执行（1）

- sample-task-hello-world：hello-world 演示任务完整跑通

## 索引维护规则

- 每次新建评估报告后，**立即**在本文件追加一行
- 删除 / 归档旧报告时，更新对应行
- 决策统计数字每周 review 一次