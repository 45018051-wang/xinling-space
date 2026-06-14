# 在 OpenClaw 中安装芯灵空间

OpenClaw 的 skill 加载约定参考这里。

## 步骤

1. 定位 OpenClaw skill 目录：
   - 默认：~/.openclaw/skills/

2. 复制：

`ash
mkdir -p ~/.openclaw/skills
cp -r /path/to/芯灵空间 ~/.openclaw/skills/xinling-space
`

3. 重启 OpenClaw 或重新加载 skill 注册表。

4. 测试：

`
芯灵，介绍你的团队
`

## OpenClaw 特殊说明

- OpenClaw 支持多 agent 编排，但需要确认版本 ≥ 1.0（参考 MANIFEST.json 的 min_tool_version）
- 如果 OpenClaw 使用 manifest 注册制，在 OpenClaw 的 manifest 文件中追加 xinling-space 指向 ~/.openclaw/skills/xinling-space/MANIFEST.json

## manifest 注册示例

`yaml
skills:
  - name: xinling-space
    path: ~/.openclaw/skills/xinling-space
    manifest: ~/.openclaw/skills/xinling-space/MANIFEST.json
    entry: president-xinling
    wake_phrase:  芯灵，
    enabled: true
`

## 验证

`
芯灵，派一个 hello-world 任务给 backend-dev
`

预期：芯灵派活给 backend-dev，backend-dev 输出 hello-world 代码。

## 故障排查

| 问题 | 排查 |
| --- | --- |
| OpenClaw 不识别 skill | 检查 manifest 注册；检查 min_tool_version |
| 中文路径问题 | 把目录改名为 xinling-space/ |
| 多 agent 串联失败 | OpenClaw 可能需要启用 sub-agent 编排模式 |

## 兼容性

参考 [MANIFEST.json](../MANIFEST.json) 中的 min_tool_version.openclaw 字段。如果你的 OpenClaw 版本低于要求，建议：

- 降级使用 install/generic.md 通用 SKILL 模式
- 或者升级 OpenClaw 到 ≥ 1.0