# 从一次玩家选择看五项分工

2026-12-18 · [升级前的 13 项](https://github.com/yedan1122/aaa-skills/tree/d2987dababe85eed14c20f2f2792c829c331cc49/skills) · [本次逐文件清单](2026-12-18-aaa-player-decisions.manifest.json) · [本次试用与验证](../validation/2026-12-18-aaa-player-decisions.md)

只更新五项，保留另外八项、全部调用标识和原目录。各项独立可用。已有的准、明、新继续用于创意选择。只有当结果取决于使用者采取行动时，才检查感知、行动与恢复。

| 专项 | 版本 | 新增的判断与资料 |
| --- | --- | --- |
| [专业推理转化](../../skills/aaa-professional-reasoning-translation-v1-4-0/SKILL.md) | 1.6.0 → 1.7.0 | [从案例到专业决定](../../skills/aaa-professional-reasoning-translation-v1-4-0/references/case-to-decision.md) · 从案例逆向可复验的条件和反例，区分局部成立与组合有效。用准、明、新看创意，按任务选择感知、行动与恢复证据。 |
| [游戏研发](../../skills/aaa-game-workflow-v2-4-0/SKILL.md) | 2.5.0 → 2.6.0 | [同场决策与整合验收](../../skills/aaa-game-workflow-v2-4-0/references/encounter-integration.md) · 从玩家选择推导规则与原型，比较同题玩法，沿实际遭遇核对反制、重试和多专业整合后的结果。 |
| [游戏QA与发布评审推理](../../skills/aaa-game-qa-release-review-v1-2-0/SKILL.md) | 1.3.0 → 1.4.0 | [行动生效与失败恢复](../../skills/aaa-game-qa-release-review-v1-2-0/references/action-recovery.md) · 评审体验、性能、经济与发布风险，从同场线索追到反制生效与再次可选，查异常胜负、长帧和漏发或重发。 |
| [交互设计推理](../../skills/aaa-interaction-design-reasoning-v1-4-0/SKILL.md) | 1.4.0 → 1.5.0 | [帮助出现与退出](../../skills/aaa-interaction-design-reasoning-v1-4-0/references/contextual-help.md) · 从真实操作辨别探索、受阻和系统忙碌，为提示设定出现、撤回和重试条件，复核撤去提示后能否独立完成。 |
| [游戏特效设计与评审推理](../../skills/aaa-game-vfx-design-review-v1-2-0/SKILL.md) | 1.6.0 → 1.7.0 | [状态、变化与同屏反馈](../../skills/aaa-game-vfx-design-review-v1-2-0/references/state-and-event.md) · 从事件和动势选择表现，分开状态、变化与反馈次数，解决阈值反复闪与同屏遮挡，保留创意和危险判读。 |

## 一条反馈，五种处理

“按键明明亮了，还是没躲过。”先根据要决定的事选入口，通常只用一项。

- 要决定技能或关卡怎么改，游戏研发先核对当时还有哪条可完成的路径，并组织同一局面的对照。
- 要判断版本能不能放行，游戏 QA 扫描真正能避伤的输入点，连同失败后复控和下一次操作一起查。
- 要决定是否追加新手教学，交互设计先区分反复受阻、主动探索、系统未就绪。没有可用机会时先修机会。
- 要决定怎样画，游戏特效先分清按钮被按下、无敌已生效和成功避伤，防止同一圈亮光暗示三种不同结果。
- 要把这次复盘转到另一个领域，专业推理转化先提取误判的原因、可控制的变量和反例。只迁移能被新场景支持的关系。

示例中的时长、配置和数值只用于区分候选。直接改字、改色、调整单个参数时继续沿用用户给定范围。

## 版本和图标

本次回读 91 个安装文件。五项目录内的 73 个非图标文件与仓库逐字节相同。五项的 14 个仓库图标文件均保留，整库 38 个图标的 Git 对象与更新前相同。五套安装包内的 AAA 系列 SVG 与 128 像素 PNG 均与原仓库对应资源一致。安装服务会重建部分默认入口图标。已尝试写回更新前的默认文件，最后回读时，专业推理转化、游戏研发、交互设计推理的默认入口文件仍与更新前不同。客户端实际显示未验证。

## 来源与使用界线

设计参考了 Nemanja Dragun 的 [gamedev-craft 固定版本](https://github.com/ndragun92/gamedev-craft/tree/3657dd668099efae6ab61447f7cbbc8040020cee)，重点借鉴对局复盘、跨专业整合、视听反馈与新手引导的提问方式。[原项目许可证](https://github.com/ndragun92/gamedev-craft/blob/3657dd668099efae6ab61447f7cbbc8040020cee/LICENSE)适用于原项目相应内容。此次依据 AAA 已有流程独立编写中文规则和示例，未引入其安装器、外部技能、项目图片或自动调度功能。所有条目保持 experimental。
