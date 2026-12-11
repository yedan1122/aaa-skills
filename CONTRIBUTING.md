# 参与维护

这个仓库用于长期管理丹爷的个人 Skill。建议围绕一个具体 Skill 或一项基础设施改进提交变更。

## 提交前

1. 阅读[维护指南](docs/maintenance.md)并核对当前版本。
2. 在对应目录修改源文件，同步 `catalog.json` 与[技能目录](skills/README.md)。
3. 运行结构检查；涉及行为变化时，补充能体现变化的真实案例。
4. 在 Pull Request 中说明问题、改动、验证结果和已知限制。

命令示例：

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_skills.py
```

## 反馈建议

通过 [Issues](https://github.com/yedan1122/aaa-skills/issues/new/choose) 提交：Skill 名称与版本、输入任务、实际表现、期望表现，以及必要的截图或脱敏案例。尚未收录的 Skill 可以在反馈中注明。

贡献第三方内容时，保留其来源与原有授权声明。AI 协助维护时同时遵守 [AGENTS.md](AGENTS.md)。
