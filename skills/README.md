# 技能目录

**已收录 11 个 Skill，覆盖 9 个分类。** 工程研发下可选工程推理或自主性能优化。特效与 TA 下可选设计评审或实时制作。

| 分类 | 数量 | 入口 |
| --- | --- | --- |
| 工程研发 | 2 | [工程推理、自主性能优化](#工程研发) |
| 游戏开发 | 1 | [游戏研发](#游戏开发) |
| 交互设计 | 1 | [交互设计推理](#交互设计) |
| 美术指导 | 1 | [美术指导推理](#美术指导) |
| 特效与 TA | 2 | [游戏特效设计与评审推理、Three.js AAA VFX Builder](#特效与-ta) |
| 通用方法 | 1 | [专业推理转化](#通用方法) |
| 游戏音频 | 1 | [游戏音频设计与评审推理](#游戏音频) |
| 游戏 QA | 1 | [游戏 QA 与发布评审](#游戏-qa) |
| 故事与编剧 | 1 | [故事与剧本创作推理](#故事与编剧) |

技术标识与各包的 `name` 一致。版本见 [catalog.json](../catalog.json)，新增内容与验证情况见[本轮记录](../docs/imports/2026-12-14-story-screenwriting-1.0.0.md)。

## 工程研发

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_工程推理_v1.2.0 | 1.2.0 | `experimental` | [打开 Skill](aaa-engineering-reasoning-v1-2-0/SKILL.md) |
| AAA_自主性能优化_v1.0.0 | 1.0.0 | `experimental` | [打开 Skill](aaa-autonomous-performance-optimization-v1-0-0/SKILL.md) |

**工程推理**　从运行证据推导实现与验收要求，按设备、负载分布、尾部风险和资源竞争比较工程方案。技术标识为 `aaa-engineering-reasoning-v1-2-0`，包含 15 个非图标文件。

**自主性能优化**　定位性能瓶颈，逐项验证优化与回归，复测端到端收益并说明停止原因。技术标识为 `aaa-autonomous-performance-optimization-v1-0-0`，包含 6 个非图标文件。详见[测量方法](aaa-autonomous-performance-optimization-v1-0-0/references/measurement.md)和[基准比较脚本](aaa-autonomous-performance-optimization-v1-0-0/scripts/compare_runs.py)。

## 游戏开发

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_游戏研发_v2.3.0 | 2.3.0 | `experimental` | [打开 Skill](aaa-game-workflow-v2-3-0/SKILL.md) |

把玩家路径、分层与经营假设落实到可玩方案。分开检验抵达目标和掌握机制，按真实行为修正设计与验收。技术标识为 `aaa-game-workflow-v2-3-0`，包含 8 个非图标文件。

## 交互设计

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_交互设计推理_v1.3.0 | 1.3.0 | `experimental` | [打开 Skill](aaa-interaction-design-reasoning-v1-3-0/SKILL.md) |

核对操作预期、可见反馈、实际写入与恢复结果，定位误操作和返工原因，修订交互要求。技术标识为 `aaa-interaction-design-reasoning-v1-3-0`，包含 4 个非图标文件。

## 美术指导

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_美术指导推理_v1.3.0 | 1.3.0 | `experimental` | [打开 Skill](aaa-art-direction-reasoning-v1-3-0/SKILL.md) |

提炼系列风格，对照认可稿、导入资源和最终画面，区分源稿返工、显示修复与审美选择。技术标识为 `aaa-art-direction-reasoning-v1-3-0`，包含 4 个非图标文件。

## 特效与 TA

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_游戏特效设计与评审推理_v1.1.0 | 1.1.0 | `experimental` | [打开 Skill](aaa-game-vfx-design-review-v1-1-0/SKILL.md) |
| Three.js AAA VFX Builder | 未声明；按安装快照保存 | `experimental` | [打开 Skill](threejs-aaa-vfx-builder/SKILL.md) |

**游戏特效设计与评审推理**　从动态参考推导特效创意和制作方案，对齐可见线索、生效范围与行动时机，评审同屏表现与接入。技术标识为 `aaa-game-vfx-design-review-v1-1-0`。含 5 份参考资料和 2 个可选脚本，具体依赖见[量测说明](aaa-game-vfx-design-review-v1-1-0/references/measurement.md)。

**Three.js AAA VFX Builder**　设计并实现 Three.js 实时特效、时序、Shader、拖尾与光学后处理。 技术标识：`threejs-aaa-vfx-builder`。当前包含 12 个与安装源一致的非图标文件。

仓库快照标识为 `0.0.0+snapshot.20261211.5094b56c`，仅用于追溯原安装源，不表示作者正式发布了该版本。保留 Majid Manzarpour 的 [MIT 许可证](threejs-aaa-vfx-builder/LICENSE)。运行源模块需由目标工程提供 Three.js；包内提及的其他 Skill 属于可选协作项。

## 通用方法

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_专业推理转化_v1.3.0 | 1.3.0 | `experimental` | [打开 Skill](aaa-professional-reasoning-translation-v1-3-0/SKILL.md) |

将模糊输入和参考转为专业判断或独立专项。当依据失效时，区分同源报告与独立证据，更新受影响的交付。技术标识为 `aaa-professional-reasoning-translation-v1-3-0`，包含 9 个非图标文件。

## 游戏 QA

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_游戏QA与发布评审推理_v1.2.0 | 1.2.0 | `experimental` | [打开 Skill](aaa-game-qa-release-review-v1-2-0/SKILL.md) |

核对玩家行为、游戏经济和发布风险，按实际机会复核视听与交互中的定向误判、迟答和缺测。技术标识为 `aaa-game-qa-release-review-v1-2-0`，包含 24 个非图标文件。

## 游戏音频

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_游戏音频设计与评审推理_v1.3.0 | 1.3.0 | `experimental` | [打开 Skill](aaa-game-audio-design-review-v1-3-0/SKILL.md) |

设计游戏音效与互动音乐，按设备和同场条件区分听感、出声、误听与迟答，修订混音和验收要求。技术标识为 `aaa-game-audio-design-review-v1-3-0`，包含 9 个非图标文件。

含 6 份参考资料及 1 个可选的本地音轨窗口检查脚本。常规设计与评审可独立完成。

## 故事与编剧

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_故事与剧本创作推理_v1.0.0 | 1.0.0 | `experimental` | [打开 Skill](aaa-story-screenwriting-reasoning-v1-0-0/SKILL.md) |

从人物的处境与选择推演剧情，安排观众得知真相的时机。可写短片、电影、连续剧和游戏剧情，也可只改一句台词。技术标识为 `aaa-story-screenwriting-reasoning-v1-0-0`，包含 6 个非图标文件。按需查阅[创意与人物](aaa-story-screenwriting-reasoning-v1-0-0/references/invention-and-character.md)、[观众预期与改稿](aaa-story-screenwriting-reasoning-v1-0-0/references/audience-and-revision.md)、[影视与剧集](aaa-story-screenwriting-reasoning-v1-0-0/references/screen-and-series.md)及[交互叙事](aaa-story-screenwriting-reasoning-v1-0-0/references/interactive.md)。

## 状态与维护

| 状态 | 含义 |
| --- | --- |
| `draft` | 已收录草稿，仍在整理 |
| `experimental` | 可用于试验，效果证据和适用边界仍需归集 |
| `validated` | 已有可核对的实际案例记录；适用边界见报告 |
| `deprecated` | 保留供追溯，已不作为当前推荐版本 |

本轮新增故事与编剧分类及故事与剧本创作推理 1.0.0。

- [2026-12-14 故事与剧本创作推理迁入与试写](../docs/imports/2026-12-14-story-screenwriting-1.0.0.md) / [源文件 SHA-256](../docs/imports/2026-12-14-story-screenwriting-1.0.0.manifest.json)

- [2026-12-14 自主性能优化迁入与验证](../docs/imports/2026-12-14-autonomous-performance-1.0.0.md) / [源文件 SHA-256](../docs/imports/2026-12-14-autonomous-performance-1.0.0.manifest.json)

- [感知与证据更新及检查范围](../docs/imports/2026-12-13-aaa-perception-evidence.md) / [源文件 SHA-256](../docs/imports/2026-12-13-aaa-perception-evidence.manifest.json)

- [前一轮七项更新及适用范围](../docs/imports/2026-12-13-aaa-seven-update.md) / [源文件 SHA-256](../docs/imports/2026-12-13-aaa-seven-update.manifest.json)

- [2026-12-13 工程推理 1.1.0 补充记录](../docs/imports/2026-12-13-engineering-1.1.0.md) / [源文件清单](../docs/imports/2026-12-13-engineering-1.1.0.manifest.json)
- [2026-12-13 更新记录与标识映射](../docs/imports/2026-12-13-installed-aaa-update.md) / [非图标源文件 SHA-256 清单](../docs/imports/2026-12-13-installed-aaa-update.manifest.json)
- [2026-12-11 历史迁入记录](../docs/imports/2026-12-11-installed-aaa.md) / [历史清单](../docs/imports/2026-12-11-installed-aaa.manifest.json)
- [2026-12-12 专业推理转化历史迁入记录](../docs/imports/2026-12-12-professional-reasoning-translation.md) / [历史清单](../docs/imports/2026-12-12-professional-reasoning-translation.manifest.json)
- [新增、更新和发布指南](../docs/maintenance.md)
- [验证记录说明](../docs/validation/README.md)
