# 第一性原理在八个 Skill 中的应用

2026-12-16 · [对照与试用结果](../validation/2026-12-16-aaa-first-principles.md) · [文件清单](2026-12-16-aaa-first-principles.manifest.json) · [图标校验](../icons/aaa-icons-v1-2026-12-16.manifest.json)

## 这次会改变哪些决定

母版在被问到“某种做法究竟是否必需”或明确要求第一性原理分析时，区分用户约定、客观限制、经验判断。拿掉做法后失效，还要看其他手段能否保住目标。保留做法却仍然失败，需要查它还缺什么条件。普通任务不多走一轮。

例如，若已经约定每份结果都必须导出，反馈再快也不能取代实际交付。若只是想预览下一个对象，逐个回放过期选择反而拖慢操作。各包各自保留判断和反例，可单独使用。

## 版本与范围

| 方向 | 仓库前版 | 原安装版 | 现版 | 使用变化 |
| --- | --- | --- | --- | --- |
| 专业推理转化 | [1.3.0](https://github.com/yedan1122/aaa-skills/tree/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-professional-reasoning-translation-v1-3-0) | 1.3.0 | [1.4.0](../../skills/aaa-professional-reasoning-translation-v1-4-0/SKILL.md) | 将参考和模糊意图转为可验证的专业决定、任务书与独立专项，按需辨析必要条件、可替换手段和充分性。 |
| 游戏研发 | [2.3.0](https://github.com/yedan1122/aaa-skills/tree/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-game-workflow-v2-3-0) | 2.3.0 | [2.4.0](../../skills/aaa-game-workflow-v2-4-0/SKILL.md) | 从玩家选择反推规则与可玩原型，拆开便利、路线取舍、资格、入账与反馈，检验成长节奏。 |
| 美术指导推理 | [1.3.0](https://github.com/yedan1122/aaa-skills/tree/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-art-direction-reasoning-v1-3-0) | 1.4.0 | [1.5.0](../../skills/aaa-art-direction-reasoning-v1-5-0/SKILL.md) | 提炼系列风格和动作身份，对照轮廓、支点与实屏表现，按需进行独立评审和反例复查。 |
| 交互设计推理 | [1.3.0](https://github.com/yedan1122/aaa-skills/tree/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-interaction-design-reasoning-v1-3-0) | 1.3.0 | [1.4.0](../../skills/aaa-interaction-design-reasoning-v1-4-0/SKILL.md) | 核对操作和实际结果，按意图区分更新目标、单次预约与逐项办理，明确切换、取消和失败恢复。 |
| 游戏特效设计与评审推理 | [1.1.0](https://github.com/yedan1122/aaa-skills/tree/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-game-vfx-design-review-v1-1-0) | 1.1.0 | [1.2.0](../../skills/aaa-game-vfx-design-review-v1-2-0/SKILL.md) | 从动态参考推导特效方案，分开验证轨迹、同帧分布与拖尾叠加，保护玩法可读性。 |
| 游戏音频设计与评审推理 | [1.3.0](https://github.com/yedan1122/aaa-skills/tree/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-game-audio-design-review-v1-3-0) | 1.3.0 | [1.4.0](../../skills/aaa-game-audio-design-review-v1-4-0/SKILL.md) | 按玩家听觉任务编排音乐与音效，在疏密场景中区分输出中断、混音遮蔽和注意转移。 |
| 故事与剧本创作推理 | [1.0.0](https://github.com/yedan1122/aaa-skills/tree/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-story-screenwriting-reasoning-v1-0-0) | 1.0.0 | [1.1.0](../../skills/aaa-story-screenwriting-reasoning-v1-1-0/SKILL.md) | 以人物选择、动作与观众预期发展原创故事、影视和游戏剧本，区分性格表达与无意的停顿。 |
| Three.js AAA VFX Builder | [快照 5094b56c](https://github.com/yedan1122/aaa-skills/tree/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/threejs-aaa-vfx-builder) | 未声明 | [快照 3dc8e599](../../skills/threejs-aaa-vfx-builder/SKILL.md) | 制作 Three.js 实时特效与着色器，分开处理画面采样、拖动预览、停顿恢复与一次性提示。 |

美术从已安装的 1.4.0 升级，保留按需的三位独立评审和主评裁决。仓库原为 1.3.0。七项版本化入口随安装源更新，旧标识到现标识的映射见清单。当前目录只保留每项的现版，旧引用可从[历史提交](https://github.com/yedan1122/aaa-skills/tree/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills)查阅。使用旧版技术标识的外部脚本应改用表中现版入口。

Three.js AAA VFX Builder 沿用技术标识与 MIT 许可证。源未声明版本，索引采用安装快照 `0.0.0+snapshot.20261216.3dc8e599`。时间轴仅更正注释，运行逻辑未改。工程推理 1.2.0、自主性能优化 1.0.0 与游戏 QA 1.2.0 的目录和索引记录不变。

## 文件依据

- 8 个安装目录回读共 95 个文件。65 个非图标文件与仓库逐字节核对，含入口、引用、脚本、模板、配置和已有许可证。仓库本轮涉及的 8 个包共 89 个文件。
- 11 套共 32 个仓库图标文件，逐项核对上次清单与本次 SHA-256。定制 SVG、PNG 和历史资源沿用原内容，目录随版本变化。新快照另存 Three.js 的同款矢量图。
- 客户端保存会把默认 SVG 改回预设。升级包各自保留与仓库匹配的定制 SVG 和 PNG。仓库入口使用定制 SVG。客户端界面的实际显示未验证。
- 清单中非图标记录用仓库相对路径，源图标记录用安装包内相对路径。计算安装快照时统一成包内路径，按路径升序，对每条路径、空字节、原始文件 SHA-256 小写十六进制及换行组成的 UTF-8 字节串求 SHA-256。

本轮维持 11 项 `experimental` 状态，未创建发布标签。
