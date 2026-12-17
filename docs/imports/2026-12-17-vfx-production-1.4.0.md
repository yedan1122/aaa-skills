# 游戏特效设计与评审推理 1.4.0

2026-12-17。在 [1.3.0](https://github.com/yedan1122/aaa-skills/tree/d0d13f65c2f6086ea7cd17f436d60ea3ed78ae33/skills/aaa-game-vfx-design-review-v1-2-0) 的元素替代与形态转化能力上更新[游戏特效入口](../../skills/aaa-game-vfx-design-review-v1-2-0/SKILL.md)。原调用标识 `aaa-game-vfx-design-review-v1-2-0` 沿用，界面与索引显示 1.4.0。仓库仍有 13 项、10 类，其余十二项不变。

## 创作时改了哪些判断

| 任务 | 新增的制作选择 |
| --- | --- |
| 从一句感受或原画开始 | 先确认谁构成谁、谁在供能、谁只是移开遮挡。再按需选用[形态与行为](../../skills/aaa-game-vfx-design-review-v1-2-0/references/form-behavior.md)，沿着一个可见部位推演过程 |
| 由动作推导资产 | 用独立运动、深度和寿命选择控制方式。区分载体移动、内部纹理、真实轮廓、独立离体与环境回应。见[制作与控制](../../skills/aaa-game-vfx-design-review-v1-2-0/references/authoring.md) |
| 交代来源 | 在[转化参考](../../skills/aaa-game-vfx-design-review-v1-2-0/references/transformation.md)中补充一处局部从连接、松脱到独立运动的试法，以及从目标反推组织方式的试法 |
| 接手原工程 | 保护已确认的落点、空隙和真实时机，优先修最早的分歧。主体成立后按实际缺口补层。保存重开和同条件回放分开验证。见[制作与复验](../../skills/aaa-game-vfx-design-review-v1-2-0/references/production.md) |
| 依据结果修正假设 | 写清原预测、相反观察、受影响的决定和下一项最小复验。新结论保留其适用条件。日常改色或讨论创意仍可直接给答案 |

## 可选量测

三个新增工具均只读用户指定的本地资料，只输出检查结果，不控制引擎。调用格式与限制见[量测说明](../../skills/aaa-game-vfx-design-review-v1-2-0/references/measurement.md)。

- [路径速度](../../skills/aaa-game-vfx-design-review-v1-2-0/scripts/path_motion.py)支持非均匀 UV、反向 UV、移动路径与二维或三维坐标，分别返回沿路径的弧长变化和标记在该坐标系下的位置变化。
- [遮罩覆盖](../../skills/aaa-game-vfx-design-review-v1-2-0/scripts/mask_coverage.py)按指定矩形和通道量测多个阈值，检查区域内保留像素数、面积占比与外框。
- [修订回读](../../skills/aaa-game-vfx-design-review-v1-2-0/scripts/check_revision.py)比较同一批的原值、修改值、重开值和下一批的基线，报告未计划变动、目标值偏差、重开回退与记录冲突。

## 来源与核对

设计调研参考 Alex_yu、DaxingVFX、moyksk001 的 [UE-VFX-Skill](https://github.com/DaxingVFX/UE-VFX-Skill/tree/de0af0208a3e659bb668b75686e7b35aeb8e3211) 中的 Unreal VFX 4.1.1 和 Handoff 1.6，特别是[主形与层次](https://github.com/DaxingVFX/UE-VFX-Skill/blob/de0af0208a3e659bb668b75686e7b35aeb8e3211/Unreal-VFX-skill/skills/unreal-vfx/references/core/layers.md)、[动态设计](https://github.com/DaxingVFX/UE-VFX-Skill/blob/de0af0208a3e659bb668b75686e7b35aeb8e3211/vfx-concept-to-niagara/skills/vfx-concept-to-niagara/SKILL.md)及[交付检查](https://github.com/DaxingVFX/UE-VFX-Skill/blob/de0af0208a3e659bb668b75686e7b35aeb8e3211/Unreal-VFX-skill/skills/unreal-vfx/references/workflow/accept.md)。原项目的[许可](https://github.com/DaxingVFX/UE-VFX-Skill/blob/de0af0208a3e659bb668b75686e7b35aeb8e3211/LICENSE)与[贡献、第三方说明](https://github.com/DaxingVFX/UE-VFX-Skill/blob/de0af0208a3e659bb668b75686e7b35aeb8e3211/CONTRIBUTORS.md)见对应仓库。

本版从事件含义和游戏镜头重新组织方法，独立编写跨引擎说明、量测脚本和测试。未引入上游程序、原文资料包、归玥材质、课程内容或下架模块。无需安装上游工具。

- 安装源和仓库各有 19 个文件，16 个非图标文件逐字节一致，含入口、界面配置、9 份参考和 5 个脚本。
- 安装后平台重新生成默认图标。独立保存的系列 SVG 和 128 像素 PNG 与仓库展示资源一致。仓库展示图标和原历史图标均未改动。
- [文件及哈希清单](2026-12-17-vfx-production-1.4.0.manifest.json)分别列出两侧图标和共同文件。[验证记录](../validation/2026-12-17-vfx-production-1.4.0.md)区分文本试用、脚本结果和未测范围。状态保留 `experimental`。
