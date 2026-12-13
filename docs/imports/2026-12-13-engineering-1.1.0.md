# 2026-12-13 · 工程推理 1.1.0 补充同步

按用户要求提交当前工程推理迭代，图标以仓库为主。实际活动安装版本为 **AAA_工程推理_v1.1.0**，来源入口和默认提示词均使用 `aaa-engineering-reasoning-v1-1-0`。

## 版本与来源

| 项目 | 结果 |
| --- | --- |
| 版本 | 1.0.0 → 1.1.0 |
| 当前入口 | [AAA_工程推理_v1.1.0](https://github.com/yedan1122/aaa-skills/blob/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-engineering-reasoning-v1-1-0/SKILL.md) |
| 历史入口 | [AAA_工程推理_v1.0.0](https://github.com/yedan1122/aaa-skills/tree/a36870af59e0e1a1659610efbb066ab1160637c1/skills/aaa-engineering-reasoning-v1-0-0) |
| 当前源包 | 16 个文件，其中 15 个非图标文件 |
| 内容一致性 | 15 个非图标文件、67,924 字节与当前安装源逐字节一致 |
| 图标 | 仓库 SVG、128 px PNG 与历史图标共 3 个文件原样保留 |

完整字节数与 SHA-256 见[迁入清单](2026-12-13-engineering-1.1.0.manifest.json)。清单只记录包内相对路径，不包含私人安装目录。

## 文件集合

新增来源文件：`references/handoff.md`, `references/reverse.md`, `references/system-design.md`。

当前源不再包含：`CHANGELOG.md`, `README.md`。这些文件保留在上述历史版本中，不混入新版目录。

当前源已更改技术标识，因此沿用真实 `name` 迁入新目录，并同步索引、首页与目录链接。旧版通过 Git 历史回查，不改写新版默认提示词以适配旧 ID。

## 图标与检查

用户指定仓库为图标维护来源。`assets/icon.svg`、`assets/icon-aaa-v1-128.png`、`assets/icon-legacy-before-aaa-v1.svg` 均逐字节保留自 `a36870a`，安装包预设图标只记录来源哈希。

已核对源文件集合、字节内容、包内相对链接、入口名称与客户端默认提示词，以及仓库结构。来源包的测试案例和验证记录按原样收录；本次没有重新执行工程业务案例，不将这些资料或结构通过视为本轮行为效果已验证。状态继续保持 `experimental`。

其他六个 Skill 的包文件保持原样；仓库仍收录七个 Skill。
