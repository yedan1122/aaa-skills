# 技能库维护指南

本仓库统一管理多个 Skill，每个 Skill 有独立目录、版本和验证记录。2026-12-11 完成基础框架初始化；当前收录情况以首页与技能目录为准。

## 新增一个 Skill

1. 从 [创作模板](../templates/README.md) 创建 `skills/<id>/SKILL.md`。
2. 填写用途、触发条件、任务边界、执行判断和输出要求；按需要添加 `references/`、`scripts/` 或 `assets/`。
3. 在根目录 `catalog.json` 的 `skills` 数组中登记该 Skill，同步 `skills/README.md` 与首页的收录数量和当前状态；首次迁入时移除已过时的“尚未收录”说明。
4. 执行结构检查，再用一个实际任务验证效果。
5. 保存源文件和验证记录，完成后提交到仓库。

### 命名与登记

技术 ID 使用小写英文字母、数字和短横线，长度不超过 64 个字符；不以短横线开头或结尾，不使用连续短横线。目录名与 `SKILL.md` 的 `name` 保持一致。

中文展示名可以延续 `AAA_工程推理_v1.0.0` 等命名。内部 ID 保持稳定，方便安装工具和已有引用继续使用。

以下是登记格式示例，**仅用于说明，尚未作为正式 Skill 收录**：

```json
{
  "id": "aaa-example",
  "display_name": "AAA_示例技能_v0.1.0",
  "version": "0.1.0",
  "category": "general",
  "status": "draft",
  "path": "skills/aaa-example",
  "summary": "说明这个 Skill 解决的问题和适用任务。"
}
```

| 字段 | 维护约定 |
|---|---|
| `id` | 唯一技术标识，与目录名、`name` 一致 |
| `display_name` | 供人阅读的名称，可使用中文 |
| `version` | 当前版本，采用 `主版本.次版本.修订号` |
| `category` | 分类，可按实际用途扩展 |
| `status` | `draft`、`experimental`、`validated` 或 `deprecated` |
| `path` | 固定为 `skills/<id>` |
| `summary` | 一句话说明用途 |
| `evidence` | 状态为 `validated` 时必填，指向 `docs/validation/` 下已有的验证记录文件 |

建议分类：`engineering`、`game-development`、`interaction-design`、`art-direction`、`vfx`、`general`、`audio`。分类不影响 Skill 的安装路径。

## 迁入已经安装的 Skill

1. 以当前活动安装目录的实际文件为来源，读取 `SKILL.md`、客户端展示名、明确版本字段和所需资源。
2. 保留原 `name`，将整个包复制到 `skills/<name>/`。原有 README、CHANGELOG、测试资料、许可证和相对路径一起保留；图标按下述来源优先级处理。
3. 根据实际用途填写分类和摘要，并核对展示名与技术 ID 的区别。可以在索引中采用中文展示名；非图标源内容保持原样。
4. 在 `docs/imports/` 记录迁入日期、版本依据、文件数量和逐文件 SHA-256，检查源文件与仓库副本一致；明确列出按约定保留或新增的仓库图标，不把展示覆盖写成原始源文件一致。
5. 同步索引、技能目录、首页和仓库变更记录。结构通过后提交；行为效果另用实际案例验证。

### 更新已收录的安装源

普通修订仍优先保留稳定技术标识。若用户要求同步的实际安装新版已经使用新的 `name`，先核对其与旧包的继承关系，再以源包真实 `name` 迁入并同步目录、索引及相对链接；不要为了维持旧目录而改写源包入口或默认提示词。记录旧新标识与版本映射，旧版本通过明确的历史提交链接回查。用户没有要求新旧并存时，当前 `skills/` 目录只保留各系列的当前版本。

更新时以新版实际文件集合为准。旧版已有、但新版已经移除的业务文件不混入新包；它们仍保存在原历史提交中。工程与特效等未变更包保持原有文件和版本。

### 图标以仓库为准

用户已指定系列图标以仓库为主时，更新安装源不得覆盖仓库已确认的图标。按同一 Skill 的继承关系保留 `assets/icon.svg`、对应 PNG 和已有历史图标，逐字节核对；保留这些资源不会改变新版非图标内容。新领域 Skill 先记录安装源预设图标，再按现有系列规范制作仓库图标。客户端实际显示与仓库资源保存分别确认，不因源包携带预设图标就回退仓库设计。

迁入来源信息使用以下可选索引字段：

| 字段 | 含义 |
| --- | --- |
| `source_version` | 源包明确声明的版本；未声明时为 `null` |
| `version_origin` | `declared` 表示沿用来源版本；`installed-snapshot` 表示仓库为安装快照分配的标识 |
| `source_manifest` | 对应的逐文件清单路径 |
| `icon` / `icon_revision` | 当前展示图标路径与独立的图标修订号 |
| `license` / `attribution` | 来源包有明确声明时记录其许可证与署名 |

源包没有版本时，使用 `0.0.0+snapshot.<日期>.<快照哈希前8位>` 记录导入基线，并在人类可读目录标注“源版本未声明”。这个值只用于识别仓库中的快照，不能写成作者发布版本。已有快照不因重复复制而改号；后续源内容变化时依据新清单建立新的导入记录。

本仓库的分类在 `catalog.json` 和技能目录中维护，实际源文件保持 `skills/<id>/` 的平铺结构，方便按独立 Skill 取用。

## 版本与新旧版并存

`catalog.json` 中的 `version` 是本仓库的版本依据。正文展示名、验证报告和发布包使用相同版本；导入的 Skill 若另有版本字段，也应同步。

| 变更类型 | 示例 | 建议处理 |
|---|---|---|
| 修订 | 修正错误、补齐边界说明 | `1.0.0` → `1.0.1`，保留 ID |
| 扩展 | 增加能力，既有用法仍适用 | `1.0.1` → `1.1.0`，保留 ID |
| 重大调整 | 目标、输入输出或核心工作方式发生变化 | 升级主版本，并记录迁移影响 |
| 新旧版同时使用 | 保留游戏研发 v1，同时试用 v2 | 分别使用 `aaa-game-development-v1`、`aaa-game-development-v2`，各自登记版本 |

仅调整图标等展示资源时，可以使用独立的 `icon_revision` 记录修订，保留主体版本和已有技术标识，同时更新资源清单与变更记录；不将图标修订写成能力升级。

每个 Skill 独立升级。无需因为其中一个 Skill 更新，就调整其它 Skill 的版本。Git 历史保留日常修订；仅在需要同时安装或长期并行维护时增加版本目录。

## 检查与验证

在仓库根目录执行以下命令。下文统一使用 `python`；系统只有 `python3` 时可替换为 `python3`，Windows 也可使用 `py -3`。

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_skills.py
```

结构检查用于确认目录、登记信息和必要字段符合本仓库约定。GitHub Actions 运行同一检查。**检查通过仅表示结构合格，不能据此宣称 Skill 已验证有效。**

效果验证按 [验证记录说明](validation/README.md) 执行。至少保留实际输入、观察结果、验收判断和局限；重要升级优先沿用相同案例比较前后差异。

| 状态 | 使用含义 |
|---|---|
| `draft` | 正在编写，尚未完成实际任务验证 |
| `experimental` | 已用于试验，需要继续观察效果与边界 |
| `validated` | 有可回查的验证记录，适用范围和限制已写明 |
| `deprecated` | 已停止推荐使用，记录替代方案或保留原因 |

`validated` 表示已有范围明确的验证证据，不代表适用于所有任务、模型或客户端。

## 安装与多设备使用

GitHub 保存的是 Skill 源文件。各客户端的安装入口、扫描目录、权限和工具能力由客户端决定；将仓库克隆到电脑后，仍需按目标客户端的规则安装所需 Skill。

建议以这个仓库作为维护源：家中和公司的电脑先拉取最新提交，再更新本机所需 Skill。若在安装目录修改内容，应把有效改动回收到仓库，避免多个副本长期分叉。

每个 Skill 尽量自带运行所需的参考资料和脚本。安装包内引用使用相对路径；仓库维护说明和验证记录保留在 `docs/`，按需查阅。

## 打包与发布

本框架不自动安装或发布 Skill。需要发布时，先完成结构检查、实际验证和版本登记，再为目标 Skill 单独打包。

下面以已经存在的 `aaa-example` 为例。打包前整理其目录，保留所需文件；命令生成的 ZIP 含一个 `aaa-example/` 顶层文件夹。

```bash
python -c "from pathlib import Path; from shutil import make_archive; Path('dist').mkdir(exist_ok=True); print(make_archive('dist/aaa-example-v0.1.0', 'zip', root_dir='skills', base_dir='aaa-example'))"
python -m zipfile -l dist/aaa-example-v0.1.0.zip
```

核对列表中有 `aaa-example/SKILL.md` 和全部必需资源，再按照目标客户端要求检查 ZIP 目录层级。发布标签建议为 `aaa-example/v0.1.0`；在 GitHub Releases 中填写该 Skill 的变更与限制，并上传独立 ZIP 附件。

GitHub 自动生成的 **Source code ZIP** 对应该标签时的整个仓库；单个 Skill 的安装包使用另外上传的 ZIP 附件。仓库通常只提交源文件，`dist/` 中的生成包不重复入库。

迁入第三方或改编 Skill 时，保留明确的来源和原有授权说明。

## 参考规范

- [Agent Skills 格式规范](https://agentskills.io/specification)
- [GitHub Releases 说明](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
