# 在 Trae 中安装芯灵空间

Trae 支持自定义 skill 目录。把芯灵空间复制到 Trae 的 skills 根目录即可。

## 步骤

1. 定位 Trae 配置目录：
   - macOS：~/Library/Application Support/Trae/
   - Windows：%APPDATA%\Trae\
   - Linux：~/.config/Trae/

2. 在配置目录下创建 skills/ 子目录（如果不存在）。

3. 复制：

`ash
# macOS / Linux
mkdir -p ~/Library/Application\ Support/Trae/skills
cp -r /path/to/芯灵空间 ~/Library/Application\ Support/Trae/skills/xinling-space
`

`powershell
# Windows PowerShell
 = Join-Path C:\Users\IT\AppData\Roaming ''Trae''
New-Item -ItemType Directory -Force -Path (Join-Path  ''skills'')
Copy-Item -LiteralPath ''C:\path\to\芯灵空间'' -Destination (Join-Path  ''skills\xinling-space'') -Recurse
`

4. 重启 Trae IDE。

5. 测试：

`
芯灵，介绍一下你的团队
`

## Trae 特殊说明

- Trae 对中文路径的支持取决于版本，建议把目录改名为 xinling-space/ 避免编码问题
- 如果 Trae 使用了不同的 skill 加载约定（例如 *.skill.yaml），参考 [generic.md](generic.md) 把 SKILL.md 转换成 Trae 期望的格式
- 唤醒语 芯灵， 需要 Trae 的 system prompt 中配置识别

## 验证

`
芯灵，派一个 hello-world 任务
`

预期：芯灵派活给 backend-dev，backend-dev 输出 hello-world 代码，qa 验收后返回。

## 故障排查

| 问题 | 排查 |
| --- | --- |
| Trae 不识别 skill | 检查 Trae 版本是否支持自定义 skill；改目录名为英文 |
| 唤醒语不生效 | 在 Trae 的 system prompt 中显式声明 芯灵， = president-xinling |
| 多 agent 串联失败 | Trae 可能不支持 sub-agent 调用，需手动触发每个 agent |