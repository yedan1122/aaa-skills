# 2026-12-13 · 当前已安装 AAA Skill 迭代同步

本次依据当前活动安装源的真实文件更新仓库。用户要求：提交当前迭代，已有图标以仓库为主，并为新增音频 Skill 补充同系列图标。本记录覆盖内容迁入和现有图标保留；音频图标的设计与检查见[图标说明](../icons/README.md)。

## 范围与版本

四项更新、一个新增。工程推理 1.0.0 与 Three.js AAA VFX Builder 的现有安装快照继续保留，当前共 7 个 Skill、7 个分类。

| 当前 Skill | 版本变化 | 原技术标识／历史版本 | 当前技术标识 | 源文件 / 非图标文件 |
| --- | --- | --- | --- | --- |
| AAA_游戏研发_v2.1.0 | 2.0.0 → 2.1.0 | [aaa-game-workflow-v2](https://github.com/yedan1122/aaa-skills/tree/67f5778d8351aaec56aa78c412b3ebb56bfe8150/skills/aaa-game-workflow-v2) | [aaa-game-workflow-v2-1-0](https://github.com/yedan1122/aaa-skills/blob/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-game-workflow-v2-1-0/SKILL.md) | 7 / 6 |
| AAA_交互设计推理_v1.1.0 | 1.0.0 → 1.1.0 | [aaa-interaction-design-reasoning-v1](https://github.com/yedan1122/aaa-skills/tree/67f5778d8351aaec56aa78c412b3ebb56bfe8150/skills/aaa-interaction-design-reasoning-v1) | [aaa-interaction-design-reasoning-v1-1-0](https://github.com/yedan1122/aaa-skills/blob/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-interaction-design-reasoning-v1-1-0/SKILL.md) | 3 / 2 |
| AAA_美术指导推理_v1.1.0 | 1.0.1 → 1.1.0 | [aaa-art-direction-reasoning-v1](https://github.com/yedan1122/aaa-skills/tree/67f5778d8351aaec56aa78c412b3ebb56bfe8150/skills/aaa-art-direction-reasoning-v1) | [aaa-art-direction-reasoning-v1-1-0](https://github.com/yedan1122/aaa-skills/blob/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-art-direction-reasoning-v1-1-0/SKILL.md) | 3 / 2 |
| AAA_专业推理转化_v1.1.0 | 1.0.0 → 1.1.0 | [aaa-professional-reasoning-translation-v1-0-0](https://github.com/yedan1122/aaa-skills/tree/67f5778d8351aaec56aa78c412b3ebb56bfe8150/skills/aaa-professional-reasoning-translation-v1-0-0) | [aaa-professional-reasoning-translation-v1-1-0](https://github.com/yedan1122/aaa-skills/blob/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-professional-reasoning-translation-v1-1-0/SKILL.md) | 9 / 8 |
| AAA_游戏音频设计与评审推理_v1.1.0 | — → 1.1.0 | 新增 | [aaa-game-audio-design-review-v1-1-0](https://github.com/yedan1122/aaa-skills/blob/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-game-audio-design-review-v1-1-0/SKILL.md) | 10 / 9 |

五个安装源共 **32 个文件**，其中 **27 个非图标文件、117,676 字节**逐字节迁入。非图标内容包括入口、客户端配置、参考资料、模板和音频可选脚本。来源预设图标的原始哈希单独记录，不将其覆盖到已确认的仓库图标上。

完整清单见 [SHA-256 manifest](2026-12-13-installed-aaa-update.manifest.json)。清单不含私人安装绝对路径；历史迁入清单保持原样。

## 技术标识迁移

本轮四个已安装新版已经改变 `name`。为保持源包、默认提示词与目录一致，仓库沿用这些真实新标识，不改写新版入口。当前目录更新到新版本，旧版可通过上表固定历史提交回查，不在活动目录中重复保留两个版本。

新版游戏研发源包不再携带旧版的 `CHANGELOG.md` 和 `tests/regression-tests.md`。本次没有把它们混入 2.1.0；两份历史文件仍可在原提交的旧包目录中读取。这是来源文件集合的变化，不代表旧版验证已为新版执行。

## 图标保留策略

游戏、交互、美术、专业转化四项从仓库旧目录逐字节保留：

- `assets/icon.svg`
- `assets/icon-aaa-v1-128.png`
- `assets/icon-legacy-before-aaa-v1.svg`

这些图标沿用 `aaa-icons-v1` 修订；目录随源标识迁移，图形和字节内容不变。工程与 Three.js VFX 的图标也继续以原仓库资源为准。音频的源预设记录在清单中，最终仓库图标使用同系列的新设计。图标覆盖属于用户明确指定的展示资源处理，不计作非图标源文件差异。

## 检查与边界

- 核对 5 个入口的 `name`、版本标题和客户端展示名，来源版本与索引一致。
- 27 个非图标文件与对应安装源逐字节一致，包内相对资源引用存在。
- 四项迁移所保留的 12 个图标资源与原仓库提交一致。
- 仓库结构检查按当前 7 项目录执行；音频图标完成后由主任务核对其新增资源与最终清单。
- 本次未运行音频分析业务脚本，也未执行游戏、交互、美术或专业转化的实际业务任务；结构、复制与图标检查不等于 Skill 行为效果验证。
- 7 项继续登记为 `experimental`，没有依据导入成功或旧版用例改成 `validated`。

本次只整理 GitHub 仓库源文件，不修改当前已安装 Skill 的内容或客户端显示设置。后续发布安装包时，应按目标客户端方式验证安装与图标显示。
