# 三项更新 · 按交付目标选择专业

2026-12-18 · [更新前版本](https://github.com/yedan1122/aaa-skills/tree/cf377e21ca31bc1fcc43f1899e48b6555dbcdbaf/skills) · [逐文件摘要](2026-12-18-aaa-task-scope.manifest.json) · [试题与复核](../validation/2026-12-18-aaa-task-scope.md)

| 专项 | 版本 | 这次的取舍 |
| --- | --- | --- |
| [游戏特效](../../skills/aaa-game-vfx-design-review-v1-2-0/SKILL.md) | 1.7.0 → 1.7.1 | 设计和评审游戏视觉特效，处理打击感、预警与判定、同屏遮挡、状态重播、元素转化和材质返修，保护已锁定的动作与规则。 |
| [专业推理转化](../../skills/aaa-professional-reasoning-translation-v1-4-0/SKILL.md) | 1.7.0 → 1.8.0 | 从案例提炼可迁移的专业判断，构建独立专项。用改变选择的证据、反例和旧题决定合并、替换、按需使用或搁置。 |
| [游戏研发](../../skills/aaa-game-workflow-v2-4-0/SKILL.md) | 2.6.0 → 2.6.1 | 从玩家选择反推规则与原型，区分机制实验、完整切片与版本放行，按交付目标确定范围并复核体验。 |

## 用同一件事验证分工

- **只改表现。** 当玩家说“残血红光一直播”，先区分持续的危险状态与刚刚跌破阈值那一下。重连恢复仍然有效的状态。没有新的触发事件，就不补一次冲击。游戏特效只精简入口说明，保留原来的专业正文、工具与案例。
- **只试一个机制。** 要验证躲闪是否来得及，用一个能调时点和复位的局面。需要整关方案时再打开[玩家体验](../../skills/aaa-game-workflow-v2-4-0/references/product-experience-acceptance.md)和[切片验收](../../skills/aaa-game-workflow-v2-4-0/templates/vertical-slice-acceptance.md)，检查首次操作、胜负解释、重试复位。检验假设和追溯来源分别查[证据约定](../../skills/aaa-game-workflow-v2-4-0/references/evidence-and-preregistration.md)与[概念出处](../../skills/aaa-game-workflow-v2-4-0/references/concepts-and-sources.md)。已有构建能否放行由 QA 主评。
- **只提炼能迁移的条件。** 恢复状态时跳过旧通知有用。如果后一次确实是新命中，去重就会丢反馈。先写清什么证据会改变做法，再找反例和最可能受损的一道旧题。参见[规则取舍](../../skills/aaa-professional-reasoning-translation-v1-4-0/references/build-specialist-skill.md)与[多轮验证](../../skills/aaa-professional-reasoning-translation-v1-4-0/references/validation-rounds.md)。直接改稿无须展开这套评审。

## 版本、来源与图标

以更新前的三项内容和系列优化试题为依据，保留稳定调用名、其他十项和全库 experimental 状态。目录名后缀沿用初次登记的版本。当前版本以目录索引、正文标题及展示名为准。

三项均已回读，共 53 份安装文件，其中 42 份非图标文件与本次提交逐字节一致。其他十项的安装文件摘要未变。仓库 13 组、38 份图标文件全部保留，三项所带的 AAA 专用 SVG 与 128 像素 PNG 均与仓库原件一致。

更新后，游戏特效、专业推理转化、游戏研发的默认图标文件与更新前不同。游戏特效、专业推理转化、游戏研发的大小入口均指向与仓库原图不符的默认图。未重复保存或修改图标清单。客户端实际显示未验证。参见[图标检查约定](../icons/README.md#更新前后的核对)。
