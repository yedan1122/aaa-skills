# AAA Skills

**丹爷的 AI 技能库**

面向工程研发、游戏开发、交互设计、美术、特效与专业推理转化的个人 AI Skill 仓库。统一管理可复用的工作方法、判断规则、参考资料与执行工具，并通过实际案例持续迭代。

## 当前状态

**当前收录 6 个 Skill，覆盖 6 个分类。** 2026-12-11 迁入 5 个已安装的 AAA 相关 Skill；2026-12-12 补入新检测到的「专业推理转化」。两次迁入共记录 49 个原始源文件，保留各包的技术标识、入口、参考资料和原有测试资料；后续修订见 [CHANGELOG.md](CHANGELOG.md)。

| 图标 | 分类 | Skill | 来源版本 |
| --- | --- | --- | --- |
| <img src="skills/aaa-engineering-reasoning-v1-0-0/assets/icon-aaa-v1-128.png" width="28" height="28" alt="AAA_工程推理_v1.0.0"> | 工程研发 | [AAA_工程推理](skills/aaa-engineering-reasoning-v1-0-0/SKILL.md) | 1.0.0 |
| <img src="skills/aaa-game-workflow-v2/assets/icon-aaa-v1-128.png" width="28" height="28" alt="AAA_游戏研发_v2.0.0"> | 游戏开发 | [AAA_游戏研发](skills/aaa-game-workflow-v2/SKILL.md) | 2.0.0 |
| <img src="skills/aaa-interaction-design-reasoning-v1/assets/icon-aaa-v1-128.png" width="28" height="28" alt="AAA_交互设计推理_v1.0.0"> | 交互设计 | [AAA_交互设计推理](skills/aaa-interaction-design-reasoning-v1/SKILL.md) | 1.0.0 |
| <img src="skills/aaa-art-direction-reasoning-v1/assets/icon-aaa-v1-128.png" width="28" height="28" alt="AAA_美术指导推理_v1.0.1"> | 美术指导 | [AAA_美术指导推理](skills/aaa-art-direction-reasoning-v1/SKILL.md) | 1.0.1 |
| <img src="skills/threejs-aaa-vfx-builder/assets/icon-aaa-v1-128.png" width="28" height="28" alt="Three.js AAA VFX Builder"> | 特效与 TA | [Three.js AAA VFX Builder](skills/threejs-aaa-vfx-builder/SKILL.md) | 源版本未声明，按安装快照保存 |
| <img src="skills/aaa-professional-reasoning-translation-v1-0-0/assets/icon-aaa-v1-128.png" width="28" height="28" alt="AAA_专业推理转化_v1.0.0"> | 通用方法 | [AAA_专业推理转化](skills/aaa-professional-reasoning-translation-v1-0-0/SKILL.md) | 1.0.0 |

6 项当前均登记为 `experimental`，表示已收录、待在本仓库归集效果验证证据。各批次的原始来源与完整性检查见 [2026-12-11 迁入记录](docs/imports/2026-12-11-installed-aaa.md)和 [2026-12-12 补充迁入记录](docs/imports/2026-12-12-professional-reasoning-translation.md)。

## 快速入口

| 我想做什么 | 从这里开始 |
| --- | --- |
| 查找已收录的 Skill | [技能目录](skills/README.md) |
| 查看整套图标与小尺寸效果 | [图标预览与说明](docs/icons/README.md) |
| 新增或迁入一个 Skill | [维护指南](docs/maintenance.md) |
| 按统一格式编写 Skill | [编写模板](templates/README.md) |
| 查看实际验证方式 | [验证记录](docs/validation/README.md) |
| 让 AI 协助维护仓库 | [维护规则](AGENTS.md) |
| 反馈效果或提出改进 | [Issues](https://github.com/yedan1122/aaa-skills/issues) |

## 收录方向

| 方向 | 主要内容 |
| --- | --- |
| 工程研发 | 需求澄清、工程推理、代码开发、项目维护与验收 |
| 游戏开发 | 游戏分析、玩法拆解、研发工作流与垂直切片 |
| 交互设计 | 意图识别、操作流程、信息组织与体验权衡 |
| 美术指导 | 风格分析、概念转化、视觉表达与制作判断 |
| 特效与 TA | 实时特效、Shader、资产制作与技术美术工具 |
| 通用方法 | 可跨项目复用的分析、推理与协作方法 |

分类用于查找；Skill 源文件统一放在 `skills/<skill-id>/`，按自身用途独立维护。

## 仓库结构

| 路径 | 职责 |
| --- | --- |
| `skills/` | 已收录 Skill 的源文件，每个 Skill 一个目录 |
| `catalog.json` | 技能索引：名称、版本、分类、状态与源文件位置 |
| `templates/` | 编写与验证模板；使用 `.template` 后缀区分 Skill 草稿模板 |
| `docs/` | 维护指南、版本约定、迁入清单与验证记录 |
| `scripts/` | 仓库结构检查工具 |
| `.github/` | 自动结构检查、反馈表单与 PR 模板 |

## 管理约定

- **一个 Skill 一个稳定标识。** 中文展示名可以保留 `AAA_工程推理_v1.0.0` 的风格，目录与 `name` 使用小写英文、数字和短横线。
- **每个 Skill 独立版本。** 版本与状态登记在 `catalog.json`；普通修订保留目录名，明确需要并存的大版本使用不同标识。
- **源文件集中维护，安装包按需发布。** 每个 Skill 应能独立取用；客户端安装与启用方式以该客户端的规则为准。
- **验证结论留有依据。** `validated` 状态需要对应的实际案例记录；结构检查通过只说明文件组织符合仓库约定。
- **模板与正式技能分开。** `templates/` 用于编写起点，`skills/` 只登记已经迁入的真实内容。

## 本地检查

使用 Python 3.11 或更新版本，在仓库根目录执行：

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_skills.py
```

提交到 `main` 或提出 Pull Request 时，GitHub Actions 会执行同一项结构检查。空框架会明确报告 0 个 Skill；不会据此生成发布包或宣称效果验证完成。

## 版本与发布

发布标签建议使用 `<skill-id>/v<version>`，例如 `aaa-engineering-reasoning/v1.0.0`。单个 Skill 的安装 ZIP 作为 Release 附件上传，GitHub 自动提供的 Source code ZIP 是整个仓库快照。

具体步骤见[维护指南](docs/maintenance.md)。仓库本身的基础设施变更记录在 [CHANGELOG.md](CHANGELOG.md)。

## 来源与授权

保留各 Skill 原有的作者、来源与许可证声明。Three.js AAA VFX Builder 保留原作者 Majid Manzarpour 的 [MIT 许可证](skills/threejs-aaa-vfx-builder/LICENSE)。仓库统一许可证尚未指定，其他 Skill 的授权信息以其明确声明为准。

## 参考

- [Agent Skills 格式规范](https://agentskills.io/specification)
- [GitHub Releases 说明](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
