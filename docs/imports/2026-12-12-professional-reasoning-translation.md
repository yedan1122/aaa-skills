# AAA 专业推理转化补充迁入记录

日期：2026-12-12（Asia/Shanghai）

## 来源与范围

再次核对当前活动安装源时，检测到尚未收录的 **AAA_专业推理转化_v1.0.0**。本批次完整迁入该包的 **6 个文件、22,097 字节**，使仓库累计收录达到 6 个 Skill、6 个分类。

本记录保存图标改版前的原始安装包基线。后续图标或配置修订以 Git 历史与仓库变更记录为准，原始哈希清单不会回写。2026-12-11 已收录的 5 个包及其历史迁入清单不属于本次补充迁入范围。

## 分类与版本依据

| 项目 | 实际记录 |
| --- | --- |
| Skill | [AAA_专业推理转化_v1.0.0](https://github.com/yedan1122/aaa-skills/blob/67f5778d8351aaec56aa78c412b3ebb56bfe8150/skills/aaa-professional-reasoning-translation-v1-0-0/SKILL.md) |
| 技术标识 | `aaa-professional-reasoning-translation-v1-0-0` |
| 分类 | 通用方法（`general`） |
| 来源版本 | `1.0.0` |
| 版本依据 | `SKILL.md` 标题与 `agents/openai.yaml` 的展示名一致 |
| 登记状态 | `experimental` |

主要用途是对齐模糊意图、判断专业依据、将模型与抽象映射到实际要求，再形成适合下游执行者的指令。只有需要复用时才进入专项 Skill 构建，因此按跨领域通用方法收录。

## 原始文件与完整性

| 文件 | 用途 |
| --- | --- |
| `SKILL.md` | 语义对齐、专业推理转化、交付与检查规则 |
| `agents/openai.yaml` | 客户端展示与图标配置 |
| `assets/icon.svg` | 原始安装图标 |
| `references/build-specialist-skill.md` | 按需构建专项 Skill |
| `references/domain-and-output.md` | 专业依据与交付组织 |
| `references/reasoning-mapping.md` | 模型、抽象与专业映射 |

完整复制原始文件，保留技术标识、正文、相对路径和客户端配置。复制时已逐字节核对 6 个文件与活动安装源一致。

每个文件的相对路径、字节数与 SHA-256 见[机器可读清单](2026-12-12-professional-reasoning-translation.manifest.json)。包级哈希按相对路径排序，将 `相对路径 + NUL + 文件 SHA-256 + LF` 拼接为 UTF-8 字节后计算 SHA-256：

```text
55226cb6c1b2c2a6d1befca37a208aee75c1c6a4763c7d2a2e1499bbf8c19953
```

清单只包含包内相对路径和内容指纹，不包含本机绝对路径或平台内部安装标识。

补充迁入完成时的检查结果：

| 检查 | 结果 |
| --- | --- |
| 来源文件与仓库原始副本 | 6 个文件逐字节一致 |
| 原始副本与本批次清单 | 6 个文件的字节数、SHA-256 均一致 |
| 仓库结构与索引 | `python scripts/validate_skills.py` 通过，共 6 个 Skill |
| 本次更新的维护文档相对文件链接 | 核对 37 处，目标均存在 |
| 差异格式 | `git diff --check` 通过 |

## 验证边界与来源授权

本次补充迁入只核对来源完整性、索引与包结构，没有重新执行该 Skill 的业务任务，也没有进行跨模型或目标客户端行为验证。状态保持 `experimental`；完整性与结构检查不能替代实际效果证据。

来源包未附独立许可证文件，本次未为其新增授权声明。已有参考文件及边界说明原样保留。

实际效果记录按[验证说明](../validation/README.md)另行归集。
