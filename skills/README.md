# 技能目录

**当前收录：6 个 Skill，6 个分类。** 2026-12-11 和 2026-12-12 两批活动安装源迁入共记录 49 个原始源文件；以下文件数为各包首次迁入时的基线。

| 分类 | 数量 | 入口 |
| --- | --- | --- |
| 工程研发 | 1 | [工程推理](#工程研发) |
| 游戏开发 | 1 | [游戏研发](#游戏开发) |
| 交互设计 | 1 | [交互设计推理](#交互设计) |
| 美术指导 | 1 | [美术指导推理](#美术指导) |
| 特效与 TA | 1 | [Three.js AAA VFX Builder](#特效与-ta) |
| 通用方法 | 1 | [专业推理转化](#通用方法) |

分类在本页与 [catalog.json](../catalog.json) 中维护，每个 Skill 源文件保持一个独立目录。技术标识沿用当前安装包中的 `name`。

## 工程研发

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_工程推理_v1.0.0 | 1.0.0 | `experimental` | [打开 Skill](aaa-engineering-reasoning-v1-0-0/SKILL.md) |

从模糊工程目标推导项目治理、架构与代码决策，并明确执行和验证依据。技术标识：`aaa-engineering-reasoning-v1-0-0`。首次迁入 15 个文件，包括参考资料、决策模板及原有测试资料。

## 游戏开发

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_游戏研发_v2.0.0 | 2.0.0 | `experimental` | [打开 Skill](aaa-game-workflow-v2/SKILL.md) |

从游戏分析、机制逆向推进到玩家体验设计、垂直切片实现与验收。技术标识：`aaa-game-workflow-v2`。首次迁入 9 个文件；来源包的英文客户端展示名完整保留，目录采用入口正文中的中文名称。

## 交互设计

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_交互设计推理_v1.0.0 | 1.0.0 | `experimental` | [打开 Skill](aaa-interaction-design-reasoning-v1/SKILL.md) |

从模糊体验诉求推导交互原理、人机分工、方案取舍和改选条件。技术标识：`aaa-interaction-design-reasoning-v1`。首次迁入入口、客户端配置与图标，共 3 个文件。

## 美术指导

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_美术指导推理_v1.0.1 | 1.0.1 | `experimental` | [打开 Skill](aaa-art-direction-reasoning-v1/SKILL.md) |

从参考与感受词提炼视觉关系，指导系列风格、素材、纹理和评图。技术标识：`aaa-art-direction-reasoning-v1`。首次迁入 3 个文件；按当前已安装的 **1.0.1** 记录版本。

## 特效与 TA

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| Three.js AAA VFX Builder | 未声明；按安装快照保存 | `experimental` | [打开 Skill](threejs-aaa-vfx-builder/SKILL.md) |

设计并实现 Three.js 实时特效、时序、Shader、拖尾与光学后处理。技术标识：`threejs-aaa-vfx-builder`。首次迁入 13 个文件，包括 6 个 TypeScript 源模块、参考文档、图标和原 [MIT 许可证](threejs-aaa-vfx-builder/LICENSE)。原作者署名为 Majid Manzarpour。

仓库快照标识为 `0.0.0+snapshot.20261211.5094b56c`，仅用于追溯本次安装源，不表示作者正式发布了该版本。运行源模块需由目标工程提供 Three.js；包内提及的其他 Skill 属于可选协作项。

## 通用方法

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_专业推理转化_v1.0.0 | 1.0.0 | `experimental` | [打开 Skill](aaa-professional-reasoning-translation-v1-0-0/SKILL.md) |

把模糊意图、现有材料与抽象判断转为有专业依据、适合下游执行的指令，并按需沉淀专项 Skill。技术标识：`aaa-professional-reasoning-translation-v1-0-0`。2026-12-12 首次迁入 6 个文件，包括入口、客户端配置、原图标和 3 份参考文档；入口标题与客户端展示名均声明版本 **1.0.0**。

## 状态与维护

| 状态 | 含义 |
| --- | --- |
| `draft` | 已收录草稿，仍在整理 |
| `experimental` | 可用于试验，效果证据和适用边界仍需归集 |
| `validated` | 已有可核对的实际案例记录；适用边界见报告 |
| `deprecated` | 保留供追溯，已不作为当前推荐版本 |

本次完成迁入完整性与结构检查，未重新执行 Skill 的业务任务；原有测试用例或静态验证结果不会自动把状态改为 `validated`。

- [2026-12-11 迁入记录与来源说明](../docs/imports/2026-12-11-installed-aaa.md) / [逐文件 SHA-256 清单](../docs/imports/2026-12-11-installed-aaa.manifest.json)
- [2026-12-12 专业推理转化迁入记录](../docs/imports/2026-12-12-professional-reasoning-translation.md) / [逐文件 SHA-256 清单](../docs/imports/2026-12-12-professional-reasoning-translation.manifest.json)
- [新增、更新和发布指南](../docs/maintenance.md)
- [验证记录说明](../docs/validation/README.md)
