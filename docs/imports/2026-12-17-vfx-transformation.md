# 元素替代与形态转化 · 2026-12-17

更新「特效与 TA」的三个入口，并把运动继承部分补入「动画指导」。共 13 项、10 类，原有调用标识、目录名和分类保持稳定。目录名末尾的数字属于历史标识，显示版本以 [catalog.json](../../catalog.json) 和入口正文为准。[更新前的完整版本](https://github.com/yedan1122/aaa-skills/tree/0a1e8a752e8f77c0f581777bad8cb0a90bd95eef/skills)可按同一目录查询。

## 同一个问题，四种制作决定

要让人看懂一个东西怎样变成另一个，先选定镜头里能认出的局部。分别判断哪些单元被替换、哪些关系发生变化、哪些线索还能说明新形态的来处。这个判断允许有些部分先独立运动，另一些部分仍受原有支撑。也允许在同一瞬间完成交接。

| 入口 | 原版本 | 更新版本 | 这项判断会改变什么 |
| --- | --- | --- | --- |
| [游戏特效设计与评审推理](../../skills/aaa-game-vfx-design-review-v1-2-0/SKILL.md) | 1.2.0 | 1.3.0 | [判断来源与构成](../../skills/aaa-game-vfx-design-review-v1-2-0/references/transformation.md)，区分重组、释放、触发和显露，选出最能消除误读的一处变化 |
| [游戏手绘特效设计与评审推理](../../skills/aaa-game-hand-drawn-vfx-design-review-v1-0-0/SKILL.md) | 1.0.0 | 1.1.0 | [决定如何接笔](../../skills/aaa-game-hand-drawn-vfx-design-review-v1-0-0/references/transformation.md)，让一条边、一个缺口或一处遮挡交代局部怎样产生 |
| [动态表现与动画指导推理](../../skills/aaa-motion-design-animation-direction-v1-0-0/SKILL.md) | 1.0.0 | 1.1.0 | [推导演出差异](../../skills/aaa-motion-design-animation-direction-v1-0-0/references/transformation.md)，让受力、松脱、转向与重新附着的先后体现主动或被动 |
| [Three.js AAA VFX Builder](../../skills/threejs-aaa-vfx-builder/SKILL.md) | 旧安装快照 | 本次安装快照 | [确定由谁控制位置与运动](../../skills/threejs-aaa-vfx-builder/references/vfx-transformation.md)，处理移动锚点、实例矩阵、跳时、中断和重复触发 |

各包可独立使用。只有任务涉及形态变化时才展开这些判断。改色、已有动作的局部调整与普通装饰照原范围执行。没有要求每个效果都先打散成粒子，也没有给重组指定统一节拍。

## 文件核对

- 每项都已在原位置更新并回读。仓库中每项的变更限于 `SKILL.md`、`agents/openai.yaml` 和一份新增参考。图册、源模块、业务脚本和原有参考资料均保持原样。
- 四项安装源共 **69** 个文件，其中 **55** 个非图标文件与仓库逐字节一致。仓库内四项共 **67** 个文件，包含沿用的 **12** 个图标资源。[逐文件清单](2026-12-17-vfx-transformation.manifest.json)分别记录源和仓库的图标、文件大小与 SHA-256。
- 保存后，平台重新生成了动画指导和 Three.js 的默认 `assets/icon.svg`。安装源内的系列 SVG 与 128 像素 PNG 已和仓库对照，仓库中 13 套[系列图标](../icons/README.md)保持原文件。客户端实际展示另行确认。
- Three.js 源版本未声明。仓库快照从 `0.0.0+snapshot.20261216.3dc8e599` 更新到 `0.0.0+snapshot.20261217.cda392c3`。快照按安装源内相对路径排序，将每个路径的 UTF-8 字节、零字节、文件 SHA-256 小写十六进制串和换行依次拼接后再计算 SHA-256。保留 Majid Manzarpour 的 [MIT 许可证](../../skills/threejs-aaa-vfx-builder/LICENSE)。

[六项试用与工具回归](../validation/2026-12-17-vfx-transformation.md)记录具体输入、建议和未验证范围。四项继续标记为 `experimental`。
