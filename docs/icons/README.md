# AAA Icons v1

2026-12-12 为当前安装的 6 个 AAA 相关 Skill 制作的统一图标。以各 Skill 的实际功能为依据，采用不同主体轮廓和统一的留白、底色与尺寸规范。

![AAA 六款图标预览](aaa-icons-v1-preview.png)

## 功能与图形

| Skill | 图形 | 对应关系 | 文件 |
| --- | --- | --- | --- |
| 工程推理 | 架构模块 | 纵向树形与三个模块，表达系统组织、分解与架构关系。 | [SVG](../../skills/aaa-engineering-reasoning-v1-0-0/assets/icon.svg) · [PNG](../../skills/aaa-engineering-reasoning-v1-0-0/assets/icon-aaa-v1-128.png) |
| 游戏研发 | 手柄 | 双握把和两个主要按键，表达可玩的游戏与体验实现。 | [SVG](../../skills/aaa-game-workflow-v2/assets/icon.svg) · [PNG](../../skills/aaa-game-workflow-v2/assets/icon-aaa-v1-128.png) |
| 交互设计推理 | 鼠标指针 | 斜向指针与明确凹口，表达用户操作、控制与选择。 | [SVG](../../skills/aaa-interaction-design-reasoning-v1/assets/icon.svg) · [PNG](../../skills/aaa-interaction-design-reasoning-v1/assets/icon-aaa-v1-128.png) |
| 美术指导推理 | 视觉之眼 | 横向眼形和菱形瞳心，表达视觉判断、风格与定调。 | [SVG](../../skills/aaa-art-direction-reasoning-v1/assets/icon.svg) · [PNG](../../skills/aaa-art-direction-reasoning-v1/assets/icon-aaa-v1-128.png) |
| Three.js AAA VFX | 闪电 | 单个折线实体，表达能量、冲击和瞬时变化。 | [SVG](../../skills/threejs-aaa-vfx-builder/assets/icon.svg) · [PNG](../../skills/threejs-aaa-vfx-builder/assets/icon-aaa-v1-128.png) |
| 专业推理转化 | 汇流箭头 | 三路输入汇为向右输出，表达意图与材料转成专业执行指令。 | [SVG](../../skills/aaa-professional-reasoning-translation-v1-0-0/assets/icon.svg) · [PNG](../../skills/aaa-professional-reasoning-translation-v1-0-0/assets/icon-aaa-v1-128.png) |

工程与专业转化分别使用纵向静态结构、横向单向汇流。交互图标保留鼠标指针的斜向轮廓和凹口，与专业转化的水平箭头形成区别。颜色辅助查找，主体轮廓承担主要辨识作用。

## 资产规范

- SVG 使用 `32 × 32` 坐标系；底板为 `#151A23`，圆角半径为 7。
- 每个图标只用一种前景色。图标内部没有文字、缩写、渐变、光晕或装饰粒子。
- 细连接线使用 3 或 3.2 个坐标单位，主要形状保留足够负空间。
- `assets/icon.svg` 是可编辑矢量源图；`assets/icon-aaa-v1-128.png` 是 128 × 128 RGBA 小图。
- 仅圆角外侧透明，底板内部完全不透明。旧图标保存在 `assets/icon-legacy-before-aaa-v1.svg`。
- 仓库包内 `agents/openai.yaml` 的 `icon_small` 和 `icon_large` 均保留 `assets/icon.svg` 路径，对应新版矢量图；PNG 可用于预览和其他客户端。
- 索引中的 `icon_revision: aaa-icons-v1` 单独标记图标修订。此次展示资源调整沿用现有 Skill 名称与主体版本。

## 制作过程

使用内置图像生成功能分别生成 6 个图形初稿，提示词见[生成提示词记录](generation-prompts.md)。初稿用于确认图形意象；部分位图底色存在不规则半透明区域，因此没有直接安装初稿。

最终图标采用仓库原有的 SVG 资源形式重新制作几何形状，统一底板、留白和线宽，并由 Inkscape 导出 PNG。预览展示的是最终 SVG/PNG，不是生成初稿。各 Skill 的推理规则、默认提示词和引用资料保持原有内容。

## 小尺寸检查

![小尺寸与单色检查](aaa-icons-v1-small-check.png)

实际检查覆盖 16、24、32 px，以及深色背景上的单色版本：

- 6 个主体轮廓均保留；未观察到明显裁切、异常透底或主体粘连。
- 工程的纵向节点结构与专业转化的横向汇流可以区分。
- 鼠标指针的斜向凹口轮廓与水平汇流箭头可以区分。
- 16 px 下，圆角、手柄按键细节和菱形瞳心的尖角会弱化；这些细节不承担唯一的识别责任。
- 24、32 px 下，连接关系与内部负空间更清楚。

这属于基于实际渲染图的静态视觉检查，不是用户识别率测试，也不代表 6 个 Skill 的行为效果已完成验证。原有 `experimental` 状态保留。

已核对仓库文件引用、PNG 尺寸与透明通道，以及 Skill 主体未被改动。当前资源哈希见[图标清单](aaa-icons-v1.manifest.json)。原始迁入清单保留其历史基线，不随本次图标修订重写。

## 客户端应用状态

本仓库已保存完整的六款图标成品，仓库包内的图标路径也对应新版资源。

当前 ChatGPT 已安装版的图标显示**尚未完成替换**：保存后的客户端内容会把图标还原为预设资源；尝试核对设置页面时，浏览器自动安全审核阻止了访问。因此不能将文件已生成、已入库写成客户端已显示新版，也不能把该情况仅归因于界面缓存。

此次尝试没有修改 Skill 的推理规则、默认提示词或引用资料。后续在客户端支持自定义图标的入口应用这些 SVG/PNG 时，再单独确认实际显示结果。

## 后续维护

更换图标时编辑 SVG 源图，重新导出 PNG，并同时检查 16、24、32 px 与单色版本。继续扩展系列时，先选择对应功能且未被现有图标占用的主体轮廓，再分配辅助颜色。

如需回查旧资源，`assets/icon-legacy-before-aaa-v1.svg` 和原始迁入记录仍可回查。更改图标路径后，同步客户端配置、目录索引与图标清单。
