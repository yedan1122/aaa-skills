# 怎样在更换制作或播放方式时保住原目标

2026-12-18 更新七项。仓库仍有 13 项、10 类，全部保留原调用标识和状态。美术指导、手绘特效、游戏研发、交互设计、游戏音频、故事与剧本六个目录及其索引条目均未变动。[查看更新前的目录](https://github.com/yedan1122/aaa-skills/tree/a8134d42846e105c36cc8cba09b35913e7ef6e63/skills)。

核心问题是换一种手段，玩家还能不能在正确的时刻看懂并做出反应。需要迁移时，先从实际结果倒推必须保留的关系，再选择怎样产生变化、将哪些信息存入资产、让现场控制什么。设备、镜头或输入条件变了，可以回头调整前面的选择。任务只涉及局部修改时，继续直接处理。

| 入口 | 版本或安装快照 | 哪个决定发生了变化 |
| --- | --- | --- |
| [专业推理转化](../../skills/aaa-professional-reasoning-translation-v1-4-0/SKILL.md) | 1.4.0 → 1.5.0 | [目标、关系与实施](../../skills/aaa-professional-reasoning-translation-v1-4-0/references/intent-and-execution.md) · 换工具前先找目标成立的必要关系，用换手段与换现场条件两种对照纠偏。 |
| [动态表现与动画指导推理](../../skills/aaa-motion-design-animation-direction-v1-0-0/SKILL.md) | 1.1.0 → 1.2.0 | [从动作到播放](../../skills/aaa-motion-design-animation-direction-v1-0-0/references/motion-transfer.md) · 区分生成动作、保存姿势和播放响应。换载体或远近景时复核眼神、支点、接触和中断。 |
| [游戏特效设计与评审推理](../../skills/aaa-game-vfx-design-review-v1-2-0/SKILL.md) | 1.4.0 → 1.5.0 | [动势、载体与实战判读](../../skills/aaa-game-vfx-design-review-v1-2-0/references/representation.md) · 按玩家需要识别的方向、时机和范围拆分实时轮廓与可预烘的材质细节。 |
| [Three.js AAA VFX Builder](../../skills/threejs-aaa-vfx-builder/SKILL.md) | snapshot.20261217.cda392c3 → snapshot.20261218.22cc69a5 | [统一时间与采样](../../skills/threejs-aaa-vfx-builder/references/motion-playback.md) · 加入均匀采样工具，处理单次片段、两种循环末帧、负时间、拖动与换档。 |
| [工程推理](../../skills/aaa-engineering-reasoning-v1-2-0/SKILL.md) | 1.2.0 → 1.3.0 | [运行时边界](../../skills/aaa-engineering-reasoning-v1-2-0/references/runtime-boundaries.md) · 用两个不同历史能否被正确区分，决定哪些信息要保留，谁负责现场状态与恢复。 |
| [自主性能优化](../../skills/aaa-autonomous-performance-optimization-v1-0-0/SKILL.md) | 1.0.0 → 1.1.0 | [成本与质量](../../skills/aaa-autonomous-performance-optimization-v1-0-0/references/representation-cost.md) · 比较制作、重建、加载和运行代价，按使用次数估算持平点，再做同条件复测。 |
| [游戏QA与发布评审推理](../../skills/aaa-game-qa-release-review-v1-2-0/SKILL.md) | 1.2.0 → 1.3.0 | [从源动作到玩家决策](../../skills/aaa-game-qa-release-review-v1-2-0/references/sample-windows.md) · 定位最早偏差，分别核对采样、显示、玩家辨认与受理结果。附时间窗口计数工具。 |

## 一次跨专业交接

例如一扇机械闸门。动作上让锁销先退，特效只在真实通行时点亮通行侧。导出时可以预存齿轮旋转和余尘，仍要保留实时开度与锁定状态。先试半开时倒转，检查锁销、通行灯和碰撞是否一致。若低档只省了单次计算却增加首次加载，按实际开门次数再比较。最后用同一事件核对屏幕上的亮灯、碰撞切换和玩家被允许通过的时刻。

## 安装与来源

- 七项已逐个在原位置更新，回读安装端的 125 份文件。仓库中这七项共 121 份文件，其中 101 份非图标文件与安装端逐字节一致。见[文件大小和 SHA-256](2026-12-18-aaa-motion-transfer.manifest.json)。
- 平台保存时重建了七项的默认图标。安装端保留的系列矢量源和 128 像素 PNG 均与原仓库一致。仓库中涉及的 20 份图标以及其他六项的图标全部原样保留。客户端显示未核验。
- Three.js 未声明来源版本，保留 [MIT 许可](../../skills/threejs-aaa-vfx-builder/LICENSE)。快照按安装目录内的相对路径排序，依次拼接路径的 UTF-8 字节、零字节、对应文件的小写十六进制 SHA-256 与换行，取整体 SHA-256 前八位。该编号用于追溯安装内容。
- [试用、脚本回归与未验证范围](../validation/2026-12-18-aaa-motion-transfer.md)单独记录。此次没有发布新标签或安装压缩包。
