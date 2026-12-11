# 创作与验证模板

这里的文件用于建立新 Skill 与验证报告。`SKILL.md.template` 使用模板扩展名，当前不作为可安装 Skill。

## 创建 Skill

在仓库根目录执行下面的命令，将 `aaa-example` 替换为准备使用的技术 ID。使用 `python3` 或 Windows 的 `py -3` 也可以运行相同代码。

```bash
python -c "from pathlib import Path; from shutil import copyfile; p=Path('skills/aaa-example'); p.mkdir(parents=True, exist_ok=False); copyfile('templates/SKILL.md.template', p/'SKILL.md')"
```

这条命令在目录已存在时会停止，便于保护现有 Skill。

然后完成以下内容：

1. 将文件头的 `name` 改为目录名，填写清楚的用途和触发条件。
2. 用实际规则替换所有“待填写”内容，删除不需要的章节；中文展示名可以使用 `AAA_中文名称_v0.1.0`。
3. 只添加任务确实需要的脚本、参考资料或资源，并使用相对路径引用。
4. 按 [维护指南](../docs/maintenance.md) 登记 `catalog.json`、执行结构检查并记录实际验证结果。

`catalog.json` 是本仓库的版本依据；模板文件头只保留 `name` 和 `description`。不同客户端需要的专用配置可在明确用途后按需添加。

## 记录验证

复制 [validation-report.md](validation-report.md) 到 `docs/validation/<skill-id>/`，使用日期和版本命名。报告填写实际结果，尚未验证的项目保持“未测”或“待验证”。

完整要求见 [验证记录说明](../docs/validation/README.md)。
