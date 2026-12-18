# 技能目录

**已收录 13 个 Skill，覆盖 10 个分类。** 工程研发下可选工程推理或自主性能优化。特效与 TA 下可选设计评审、手绘创作或实时制作。

| 分类 | 数量 | 入口 |
| --- | --- | --- |
| 工程研发 | 2 | [工程推理、自主性能优化](#工程研发) |
| 游戏开发 | 1 | [游戏研发](#游戏开发) |
| 交互设计 | 1 | [交互设计推理](#交互设计) |
| 美术指导 | 1 | [美术指导推理](#美术指导) |
| 动画指导 | 1 | [动态表现与动画指导推理](#动画指导) |
| 特效与 TA | 3 | [游戏特效设计与评审推理、游戏手绘特效、Three.js AAA VFX Builder](#特效与-ta) |
| 通用方法 | 1 | [专业推理转化](#通用方法) |
| 游戏音频 | 1 | [游戏音频设计与评审推理](#游戏音频) |
| 游戏 QA | 1 | [游戏 QA 与发布评审](#游戏-qa) |
| 故事与编剧 | 1 | [故事与剧本创作推理](#故事与编剧) |

技术标识与各包的 `name` 一致。版本见 [catalog.json](../catalog.json)，最新试用见[三项分工与答卷对照](../docs/validation/2026-12-18-aaa-task-scope.md)。同日另见[五项玩家体验判断](../docs/validation/2026-12-18-aaa-player-decisions.md)、[八项创意判断](../docs/validation/2026-12-18-aaa-creative-review.md)及[七项更新与复核](../docs/validation/2026-12-18-aaa-motion-transfer.md)。历史记录见[游戏特效 1.4.0 的对照与回归](../docs/validation/2026-12-17-vfx-production-1.4.0.md)、[元素替代与形态转化](../docs/validation/2026-12-17-vfx-transformation.md)、[手绘特效](../docs/validation/2026-12-17-hand-drawn-vfx-1.0.0.md)、[动画指导](../docs/validation/2026-12-17-motion-direction-1.0.0.md)和[上一轮升级](../docs/validation/2026-12-16-aaa-first-principles.md)。

## 工程研发

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_工程推理_v1.3.0 | 1.3.0 | `experimental` | [打开 Skill](aaa-engineering-reasoning-v1-2-0/SKILL.md) |
| AAA_自主性能优化_v1.1.0 | 1.1.0 | `experimental` | [打开 Skill](aaa-autonomous-performance-optimization-v1-0-0/SKILL.md) |

**工程推理**　从运行证据推导实现与验收要求，按设备、负载分布、尾部风险和资源竞争比较工程方案。技术标识为 `aaa-engineering-reasoning-v1-2-0`，包含 16 个非图标文件。另见[运行时边界](aaa-engineering-reasoning-v1-2-0/references/runtime-boundaries.md)。

**自主性能优化**　定位性能瓶颈，逐项验证优化与回归，复测端到端收益并说明停止原因。技术标识为 `aaa-autonomous-performance-optimization-v1-0-0`，包含 7 个非图标文件。详见[测量方法](aaa-autonomous-performance-optimization-v1-0-0/references/measurement.md)和[基准比较脚本](aaa-autonomous-performance-optimization-v1-0-0/scripts/compare_runs.py)。另见[成本与质量](aaa-autonomous-performance-optimization-v1-0-0/references/representation-cost.md)。

## 游戏开发

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_游戏研发_v2.6.1 | 2.6.1 | `experimental` | [打开 Skill](aaa-game-workflow-v2-4-0/SKILL.md) |

按玩家选择设计机制和关卡。小实验能操作、能观察、能复位即可。完整切片查[玩家体验](aaa-game-workflow-v2-4-0/references/product-experience-acceptance.md)和[切片验收](aaa-game-workflow-v2-4-0/templates/vertical-slice-acceptance.md)。技术标识为 `aaa-game-workflow-v2-4-0`，包含 11 个非图标文件。创意比较见[玩法与体验](aaa-game-workflow-v2-4-0/references/creative-review.md)。参见[同场决策与整合验收](aaa-game-workflow-v2-4-0/references/encounter-integration.md)。

## 交互设计

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_交互设计推理_v1.5.0 | 1.5.0 | `experimental` | [打开 Skill](aaa-interaction-design-reasoning-v1-4-0/SKILL.md) |

核对操作和实际结果，按意图区分更新目标、单次预约与逐项办理，明确切换、取消和失败恢复。技术标识为 `aaa-interaction-design-reasoning-v1-4-0`，包含 5 个非图标文件。参见[帮助出现与退出](aaa-interaction-design-reasoning-v1-4-0/references/contextual-help.md)。

## 美术指导

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_美术指导推理_v1.6.0 | 1.6.0 | `experimental` | [打开 Skill](aaa-art-direction-reasoning-v1-5-0/SKILL.md) |

提炼系列风格和动作身份，对照轮廓、支点与实屏表现，按需进行独立评审和反例复查。技术标识为 `aaa-art-direction-reasoning-v1-5-0`，包含 9 个非图标文件。创意比较见[视觉选稿](aaa-art-direction-reasoning-v1-5-0/references/creative-review.md)。

## 动画指导

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_动态表现与动画指导推理_v1.3.0 | 1.3.0 | `experimental` | [打开 Skill](aaa-motion-design-animation-direction-v1-0-0/SKILL.md) |

从静态图、实录、工程或一句感受，判断动作的原因、支点、先后和收尾。技术标识为 `aaa-motion-design-animation-direction-v1-0-0`。含八份参考资料和一个可选的 Python 轨迹检查脚本。另见[从动作到播放](aaa-motion-design-animation-direction-v1-0-0/references/motion-transfer.md)。创意比较见[表演差异](aaa-motion-design-animation-direction-v1-0-0/references/creative-review.md)。

- 物件拆散、转化或重组时，参照[运动继承与约束变化](aaa-motion-design-animation-direction-v1-0-0/references/transformation.md)，确定松开、转向、接合和打断后由谁控制。
- 做主界面时，先看[Spine 分层、遮挡与打断](aaa-motion-design-animation-direction-v1-0-0/references/spine-ui.md)。做角色或怪物时，看[性格表演与支撑](aaa-motion-design-animation-direction-v1-0-0/references/performance.md)。
- 给环境、物件和机关安排节奏时，看[对象与约束](aaa-motion-design-animation-direction-v1-0-0/references/world-and-machines.md)和[风格迁移](aaa-motion-design-animation-direction-v1-0-0/references/rhythm-and-style.md)。
- 已有动作样本时，看[检查方法和示例输入](aaa-motion-design-animation-direction-v1-0-0/references/verification.md)。[轨迹脚本](aaa-motion-design-animation-direction-v1-0-0/scripts/motion_probe.py)读取本地 CSV，无需第三方库。

## 特效与 TA

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_游戏特效设计与评审推理_v1.7.1 | 1.7.1 | `experimental` | [打开 Skill](aaa-game-vfx-design-review-v1-2-0/SKILL.md) |
| AAA_游戏手绘特效设计与评审推理_v1.2.0 | 1.2.0 | `experimental` | [打开 Skill](aaa-game-hand-drawn-vfx-design-review-v1-0-0/SKILL.md) |
| Three.js AAA VFX Builder | 未声明，按安装快照保存 | `experimental` | [打开 Skill](threejs-aaa-vfx-builder/SKILL.md) |

**游戏特效设计与评审推理**　处理打击感、残血反复闪和重连补播等视觉问题。从[整体与局部的关系](aaa-game-vfx-design-review-v1-2-0/references/transformation.md)判断来源和变化，用[形态与行为](aaa-game-vfx-design-review-v1-2-0/references/form-behavior.md)推导主形与运动。技术标识为 `aaa-game-vfx-design-review-v1-2-0`，共有 12 份参考资料和 5 个可选脚本。另见[动势、载体与实战判读](aaa-game-vfx-design-review-v1-2-0/references/representation.md)。创意比较见[事件与动作](aaa-game-vfx-design-review-v1-2-0/references/creative-review.md)。参见[状态、变化与同屏反馈](aaa-game-vfx-design-review-v1-2-0/references/state-and-event.md)。

- 从定稿推演运动、选择曲面或轨迹、检查 UV 与关键帧之间的速度，见[制作与控制](aaa-game-vfx-design-review-v1-2-0/references/authoring.md)。
- 需要把已有画面做准、保护已确认内容或交付可编辑工程时，见[制作、保护与复验](aaa-game-vfx-design-review-v1-2-0/references/production.md)。
- [量测说明](aaa-game-vfx-design-review-v1-2-0/references/measurement.md)覆盖原有的颜色轮廓与时间重叠，以及新增的沿程速度、遮罩覆盖、修改前后与重开值。日常创意和局部文字修改可直接完成。

**游戏手绘特效设计与评审推理**　按画面核对手绘特效原作，分析受力、剪影、材质和逐帧节奏，指导原创设计与改稿。技术标识为 `aaa-game-hand-drawn-vfx-design-review-v1-0-0`。共 15 份参考资料，参见[形态转化与逐帧衔接](aaa-game-hand-drawn-vfx-design-review-v1-0-0/references/transformation.md)，用同一处折线或空隙交代新旧形体的联系。另见[取证方法](aaa-game-hand-drawn-vfx-design-review-v1-0-0/references/atlas.md)和[84 类进度](aaa-game-hand-drawn-vfx-design-review-v1-0-0/references/types.md)。下载完整目录后，在浏览器中打开 `assets/atlas.html` 可并排查看原作分析。创意比较见[笔形与接力](aaa-game-hand-drawn-vfx-design-review-v1-0-0/references/creative-review.md)。

**Three.js AAA VFX Builder**　制作 Three.js 实时特效与着色器，分开处理画面采样、拖动预览、停顿恢复与一次性提示。技术标识为 `threejs-aaa-vfx-builder`。[形态转化与实时交接](threejs-aaa-vfx-builder/references/vfx-transformation.md)覆盖移动来源、目标坐标、实例更新、回放与中断。当前包含 15 个非图标文件。见[统一时间与采样](threejs-aaa-vfx-builder/references/motion-playback.md)和[均匀采样模块](threejs-aaa-vfx-builder/assets/vfx-kit/MotionTrack.ts)。

仓库快照标识为 `0.0.0+snapshot.20261218.22cc69a5`，仅用于追溯本次安装源，不表示作者正式发布了该版本。保留 Majid Manzarpour 的 [MIT 许可证](threejs-aaa-vfx-builder/LICENSE)。运行源模块需由目标工程提供 Three.js。包内提及的其他 Skill 属于可选协作项。

## 通用方法

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_专业推理转化_v1.8.0 | 1.8.0 | `experimental` | [打开 Skill](aaa-professional-reasoning-translation-v1-4-0/SKILL.md) |

将参考和模糊意图转为可验证的专业决定、任务书与独立专项，依据反例和旧题决定[何时采用新规则](aaa-professional-reasoning-translation-v1-4-0/references/build-specialist-skill.md)。技术标识为 `aaa-professional-reasoning-translation-v1-4-0`，包含 12 个非图标文件。另见[目标、关系与实施](aaa-professional-reasoning-translation-v1-4-0/references/intent-and-execution.md)。创意比较见[专业迁移与对照](aaa-professional-reasoning-translation-v1-4-0/references/creative-review.md)。参见[从案例到专业决定](aaa-professional-reasoning-translation-v1-4-0/references/case-to-decision.md)。

## 游戏 QA

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_游戏QA与发布评审推理_v1.4.0 | 1.4.0 | `experimental` | [打开 Skill](aaa-game-qa-release-review-v1-2-0/SKILL.md) |

核对玩家行为、游戏经济和发布风险，按实际机会复核视听与交互中的定向误判、迟答和缺测。技术标识为 `aaa-game-qa-release-review-v1-2-0`，包含 27 个非图标文件。核对短提示时，按需用[从源动作到玩家决策](aaa-game-qa-release-review-v1-2-0/references/sample-windows.md)与[时间窗口工具](aaa-game-qa-release-review-v1-2-0/scripts/sample_windows.py)。参见[行动生效与失败恢复](aaa-game-qa-release-review-v1-2-0/references/action-recovery.md)。

## 游戏音频

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_游戏音频设计与评审推理_v1.5.0 | 1.5.0 | `experimental` | [打开 Skill](aaa-game-audio-design-review-v1-4-0/SKILL.md) |

按玩家听觉任务编排音乐与音效，在疏密场景中区分输出中断、混音遮蔽和注意转移。技术标识为 `aaa-game-audio-design-review-v1-4-0`，包含 10 个非图标文件。创意比较见[声音构思](aaa-game-audio-design-review-v1-4-0/references/creative-review.md)。

含 7 份参考资料及 1 个可选的本地音轨窗口检查脚本。常规设计与评审可独立完成。

## 故事与编剧

| 名称 | 来源版本 | 状态 | 源文件 |
| --- | --- | --- | --- |
| AAA_故事与剧本创作推理_v1.2.0 | 1.2.0 | `experimental` | [打开 Skill](aaa-story-screenwriting-reasoning-v1-1-0/SKILL.md) |

以人物选择、动作与观众预期发展原创故事、影视和游戏剧本，区分性格表达与无意的停顿。技术标识为 `aaa-story-screenwriting-reasoning-v1-1-0`，包含 7 个非图标文件。按需查阅[创意与人物](aaa-story-screenwriting-reasoning-v1-1-0/references/invention-and-character.md)、[观众预期与改稿](aaa-story-screenwriting-reasoning-v1-1-0/references/audience-and-revision.md)、[影视与剧集](aaa-story-screenwriting-reasoning-v1-1-0/references/screen-and-series.md)及[交互叙事](aaa-story-screenwriting-reasoning-v1-1-0/references/interactive.md)。创意比较见[选择和信息](aaa-story-screenwriting-reasoning-v1-1-0/references/creative-review.md)。

## 状态与维护

| 状态 | 含义 |
| --- | --- |
| `draft` | 已收录草稿，仍在整理 |
| `experimental` | 可用于试验，效果证据和适用边界仍需归集 |
| `validated` | 已有可核对的实际案例记录；适用边界见报告 |
| `deprecated` | 保留供追溯，已不作为当前推荐版本 |

2026-12-17 在元素转化更新后，将游戏特效设计与评审推理单独升级到 1.4.0。调用标识和图标保留，其余十二项保持原版本。

- [准、明、新的八项更新](../docs/imports/2026-12-18-aaa-creative-review.md) / [逐文件清单](../docs/imports/2026-12-18-aaa-creative-review.manifest.json) / [试用与复核](../docs/validation/2026-12-18-aaa-creative-review.md)

- [七项更新及版本对照](../docs/imports/2026-12-18-aaa-motion-transfer.md) / [逐文件清单](../docs/imports/2026-12-18-aaa-motion-transfer.manifest.json) / [试用与回归](../docs/validation/2026-12-18-aaa-motion-transfer.md)

- [游戏特效 1.4.0](../docs/imports/2026-12-17-vfx-production-1.4.0.md) / [逐文件清单](../docs/imports/2026-12-17-vfx-production-1.4.0.manifest.json) / [对照与验证](../docs/validation/2026-12-17-vfx-production-1.4.0.md)

- [元素替代与形态转化](../docs/imports/2026-12-17-vfx-transformation.md) / [逐文件清单](../docs/imports/2026-12-17-vfx-transformation.manifest.json) / [试用与验证](../docs/validation/2026-12-17-vfx-transformation.md)

- [游戏手绘特效迁入](../docs/imports/2026-12-17-hand-drawn-vfx-1.0.0.md) / [逐文件清单](../docs/imports/2026-12-17-hand-drawn-vfx-1.0.0.manifest.json) / [试用与验证](../docs/validation/2026-12-17-hand-drawn-vfx-1.0.0.md)

- [动态表现与动画指导推理迁入](../docs/imports/2026-12-17-motion-direction-1.0.0.md) / [逐文件清单](../docs/imports/2026-12-17-motion-direction-1.0.0.manifest.json) / [试用与验证](../docs/validation/2026-12-17-motion-direction-1.0.0.md)

- [2026-12-16 升级内容与前后版本](../docs/imports/2026-12-16-aaa-first-principles.md) / [文件清单](../docs/imports/2026-12-16-aaa-first-principles.manifest.json) / [对照与验证](../docs/validation/2026-12-16-aaa-first-principles.md)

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
