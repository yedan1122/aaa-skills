# 感知与证据 · 2026-12-13

对照[同步前的八项源码](https://github.com/yedan1122/aaa-skills/tree/888270357cbc70eef9508e032feb8d8d383a804b/skills)与九个活动安装目录。五项已变更技术标识，按各自新版入口迁移。首次收录游戏特效设计与评审推理 1.1.0，与 Three.js AAA VFX Builder 同属特效与 TA 分类。现在共九项、八类，均为 `experimental`。

| 专项 | 上个版本 | 本轮版本与入口 | 非图标文件数 |
| --- | --- | --- | ---: |
| AAA_专业推理转化 | [aaa-professional-reasoning-translation-v1-2-0](https://github.com/yedan1122/aaa-skills/tree/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-professional-reasoning-translation-v1-2-0) | [aaa-professional-reasoning-translation-v1-3-0](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-professional-reasoning-translation-v1-3-0/SKILL.md) | 9 |
| AAA_美术指导推理 | [aaa-art-direction-reasoning-v1-2-0](https://github.com/yedan1122/aaa-skills/tree/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-art-direction-reasoning-v1-2-0) | [aaa-art-direction-reasoning-v1-3-0](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-art-direction-reasoning-v1-3-0/SKILL.md) | 4 |
| AAA_游戏研发 | [aaa-game-workflow-v2-2-0](https://github.com/yedan1122/aaa-skills/tree/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-game-workflow-v2-2-0) | [aaa-game-workflow-v2-3-0](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-game-workflow-v2-3-0/SKILL.md) | 8 |
| AAA_交互设计推理 | [aaa-interaction-design-reasoning-v1-2-0](https://github.com/yedan1122/aaa-skills/tree/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-interaction-design-reasoning-v1-2-0) | [aaa-interaction-design-reasoning-v1-3-0](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-interaction-design-reasoning-v1-3-0/SKILL.md) | 4 |
| AAA_游戏音频设计与评审推理 | [aaa-game-audio-design-review-v1-2-0](https://github.com/yedan1122/aaa-skills/tree/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-game-audio-design-review-v1-2-0) | [aaa-game-audio-design-review-v1-3-0](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-game-audio-design-review-v1-3-0/SKILL.md) | 9 |
| AAA_游戏特效设计与评审推理 | 首次收录 | [aaa-game-vfx-design-review-v1-1-0](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-game-vfx-design-review-v1-1-0/SKILL.md) | 9 |

## 哪些判断会变

- 专业推理转化要求专项能区分失效的原始记录、由它生成的摘要和仍适用的独立观察。判断变化时，修订对应的执行要求与验收预期。
- 游戏研发把合法抵达与掌握机制分别验收。交互设计区分可见预览、实际写入和恢复后的可用状态。
- 美术指导对照源稿、导入资源与最终展示。游戏音频分开判断听感、实际出声和操作中的辨识。
- 游戏特效按同一实例核对画面、真实生效区与行动时机。缺少判定记录时，只保留画面本身能支持的观察。

## 版本和图标核对

迁入的 6 个安装目录共 66 个文件。43 个非图标文件原样复制，包括入口、客户端配置、脚本、参考资料和模板。图标按仓库约定整理后，这六项共 61 个文件。详见[逐文件 SHA-256](./2026-12-13-aaa-perception-evidence.manifest.json)和[九款图标清单](../icons/aaa-icons-v1-nine.manifest.json)。

- 既有八套图标和历史资源共 23 个文件，逐字节核对。五个更新目录中，安装源的定制 SVG 与仓库入口 SVG 相同，不重复保留别名。安装源的系统预设不覆盖仓库图标。
- 新增特效专项将定制图形 `assets/icon-aaa-v1.svg` 用作 `assets/icon.svg`，保留原 PNG，源包预设另存为 `assets/icon-legacy-before-aaa-v1.svg`。
- 工程、游戏 QA 与 Three.js 工具目录均不改动。工程和 QA 的客户端配置与活动安装源仅存在 YAML 表达差异，解析结果一致。Three.js 工具继续保留原快照与 MIT 许可。

## 检查和适用范围

本轮在 Python 3.12、PyYAML 6.0.3、NumPy 2.3.5 和 FFmpeg 7.1.6 下检查。以下命令可在仓库根目录执行。

```bash
python3 scripts/validate_skills.py
python3 -B -m unittest discover -s skills/aaa-game-qa-release-review-v1-2-0/tests -p "test_*.py" -v
```

| 输入 | 实际检查 | 局限 |
| --- | --- | --- |
| 当前目录和索引 | 9 项通过结构检查，逐文件复核内容和图标 | 不能据此认定客户端显示效果 |
| QA 离线用例 | 21 项通过，覆盖帧统计、玩家分群与提示判断 | 不含真实经营或玩家数据 |
| [特效区间示例](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-game-vfx-design-review-v1-1-0/references/measurement.md) | 1 秒内平均 1.3 层，峰值 2 层，累计峰值 400 毫秒。重复实例编号被拒绝 | 只验证时间区间，不代表像素覆盖或 GPU 开销 |
| 特效颜色轮廓 | 同一片段三帧重测与原记录一致。空掩膜没有输出虚构位移 | 原视频未入库。颜色外框不能证明玩法判定 |

更新前后的对照案例中，旧版与新版都能在加载了错误图集时暂缓改画。补充低配设备的独立观察后，新版保留了低配画面模糊的现象，撤回对其图集版本的推断。该案例只检查这一项返修决定。尚未对全部专业进行重复盲评、真机或真人效果验收，也未取得用户对新版实际表现的确认。
