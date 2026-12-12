# 当前已安装 AAA Skill 迁入记录

日期：2026-12-11（Asia/Shanghai）

## 来源与范围

本批次依据当前活动安装目录的实际文件，收录 4 个 AAA 系列 Skill，以及名称包含 AAA 的 Three.js AAA VFX Builder。共 **5 个 Skill、43 个文件、197,437 字节**。

游戏研发 v1 未出现在本次活动安装源中，因此没有依据历史名称补建。分类按实际用途填写；技术标识沿用各包的 `name`，保留客户端配置和包内相对路径。

## 分类与版本依据

| 分类 | Skill | 来源版本 | 版本依据 | 文件数 |
| --- | --- | --- | --- | ---: |
| 工程研发 | [AAA_工程推理](https://github.com/yedan1122/aaa-skills/blob/a36870af59e0e1a1659610efbb066ab1160637c1/skills/aaa-engineering-reasoning-v1-0-0/SKILL.md) | 1.0.0 | `metadata.version`、标题和客户端展示名一致 | 15 |
| 游戏开发 | [AAA_游戏研发](https://github.com/yedan1122/aaa-skills/blob/67f5778d8351aaec56aa78c412b3ebb56bfe8150/skills/aaa-game-workflow-v2/SKILL.md) | 2.0.0 | 入口标题与原 CHANGELOG 一致 | 9 |
| 交互设计 | [AAA_交互设计推理](https://github.com/yedan1122/aaa-skills/blob/67f5778d8351aaec56aa78c412b3ebb56bfe8150/skills/aaa-interaction-design-reasoning-v1/SKILL.md) | 1.0.0 | 入口标题与客户端展示名一致 | 3 |
| 美术指导 | [AAA_美术指导推理](https://github.com/yedan1122/aaa-skills/blob/67f5778d8351aaec56aa78c412b3ebb56bfe8150/skills/aaa-art-direction-reasoning-v1/SKILL.md) | 1.0.1 | 当前入口标题与客户端展示名一致 | 3 |
| 特效与 TA | [Three.js AAA VFX Builder](../../skills/threejs-aaa-vfx-builder/SKILL.md) | 未声明 | 全部包内资料未找到 Skill 版本字段，按安装快照标识 | 13 |

Three.js 快照在索引中的版本为 `0.0.0+snapshot.20261211.5094b56c`，`source_version` 为 `null`，`version_origin` 为 `installed-snapshot`。这个编号只用于识别本次归档内容，不推断作者原始发布版本。

## 保存方式与完整性

- 完整复制每个安装包的全部文件，没有改写 Skill 入口或资源内容。
- 保留原有 README、CHANGELOG、tests、agents 配置、图标、参考资料、模板和许可证。
- 游戏研发在索引中采用入口标题的中文展示名，来源包中的英文客户端展示名原样保存。
- 为每个文件记录相对路径、字节数和 SHA-256，并核对仓库副本与活动安装源逐字节一致。
- 包级快照哈希由按相对路径排序的 `相对路径 + NUL + 文件SHA-256 + LF` UTF-8 字节计算 SHA-256 得到。

详见[机器可读清单](2026-12-11-installed-aaa.manifest.json)。清单只记录归档内容，不包含本机绝对路径或平台内部安装标识。

本批次提交前的实际检查结果：

| 检查 | 结果 |
| --- | --- |
| 仓库结构与索引 | 5 个 Skill 通过 |
| 原始文件、仓库副本与清单 | 43 个文件全部一致 |
| Markdown 相对文件链接 | 核对 50 处，未发现缺失目标 |
| 客户端图标引用 | 5 个包的图标均存在 |
| 仓库维护文件差异格式 | `git diff --check` 通过 |

## 验证边界

本次执行的是来源完整性、目录结构、元数据及引用检查，5 项均登记为 `experimental`。此次没有重新运行业务任务、生成游戏或渲染特效。

| 来源包中的资料 | 可支持的结论 |
| --- | --- |
| 工程推理 `tests/validation.json` | 原记录为静态检查，明确写有 `behavior_tests: NOT_RUN` 和 `platform_installation: NOT_TESTED` |
| 工程推理的 14 个案例及评估文档 | 案例与评估协议已保存；不表示独立智能体试验已经完成 |
| 游戏研发的 8 个回归案例 | 测试提示与预期已保存；不表示案例已经实际运行通过 |
| 交互、美术、Three.js 的安装资料 | 源包齐全；包内没有可直接用于本仓库 `validated` 状态的效果报告 |

上述记录保留的是各自编写时的状态。本次已经观测到这些包位于活动安装目录；这不等同于完成目标客户端的逐项运行验证。

## 来源授权与运行条件

Three.js AAA VFX Builder 的 [LICENSE](../../skills/threejs-aaa-vfx-builder/LICENSE) 为 MIT，原署名是 **Copyright (c) 2026 Majid Manzarpour**，已完整保留。其余四个包没有独立许可证文件，本次未为它们新增授权声明。

Three.js 包的代码需要目标工程提供 `three` 及相关 addons；它是一组接入项目的源模块。其入口提及的其他 Three.js Skill 是可选协作项，原说明允许缺少时使用项目现有入口，不构成本次必须额外迁入的依赖。

## 后续维护

新的功能修改在对应 Skill 内单独递增版本；新增迁入批次保存新的日期与哈希清单。历史迁入清单作为当时快照保留，后续修改不会回写旧清单。实际效果记录按[验证说明](../validation/README.md)另行归集。
