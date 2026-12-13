# 2026-12-13 · 七项 AAA 专项更新

本轮从七个独立版本包同步源码。游戏研发为 2.2.0，其余六项为 1.2.0。标识取自新版入口，目录和默认提示词与之对应。当时每个专项只保留一个版本。可从[迁移前的仓库目录](https://github.com/yedan1122/aaa-skills/tree/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills)回查旧版。

| 专项 | 旧版与历史目录 | 本轮对应版本 | 包内文件数 |
| --- | --- | --- | ---: |
| AAA_工程推理 | [aaa-engineering-reasoning-v1-1-0](https://github.com/yedan1122/aaa-skills/tree/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-engineering-reasoning-v1-1-0) | [aaa-engineering-reasoning-v1-2-0](../../skills/aaa-engineering-reasoning-v1-2-0/SKILL.md) | 17 |
| AAA_游戏研发 | [aaa-game-workflow-v2-1-0](https://github.com/yedan1122/aaa-skills/tree/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-game-workflow-v2-1-0) | [aaa-game-workflow-v2-2-0](https://github.com/yedan1122/aaa-skills/blob/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-game-workflow-v2-2-0/SKILL.md) | 10 |
| AAA_交互设计推理 | [aaa-interaction-design-reasoning-v1-1-0](https://github.com/yedan1122/aaa-skills/tree/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-interaction-design-reasoning-v1-1-0) | [aaa-interaction-design-reasoning-v1-2-0](https://github.com/yedan1122/aaa-skills/blob/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-interaction-design-reasoning-v1-2-0/SKILL.md) | 6 |
| AAA_美术指导推理 | [aaa-art-direction-reasoning-v1-1-0](https://github.com/yedan1122/aaa-skills/tree/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-art-direction-reasoning-v1-1-0) | [aaa-art-direction-reasoning-v1-2-0](https://github.com/yedan1122/aaa-skills/blob/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-art-direction-reasoning-v1-2-0/SKILL.md) | 6 |
| AAA_专业推理转化 | [aaa-professional-reasoning-translation-v1-1-0](https://github.com/yedan1122/aaa-skills/tree/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-professional-reasoning-translation-v1-1-0) | [aaa-professional-reasoning-translation-v1-2-0](https://github.com/yedan1122/aaa-skills/blob/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-professional-reasoning-translation-v1-2-0/SKILL.md) | 11 |
| AAA_游戏音频设计与评审推理 | [aaa-game-audio-design-review-v1-1-0](https://github.com/yedan1122/aaa-skills/tree/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-game-audio-design-review-v1-1-0) | [aaa-game-audio-design-review-v1-2-0](https://github.com/yedan1122/aaa-skills/blob/888270357cbc70eef9508e032feb8d8d383a804b/skills/aaa-game-audio-design-review-v1-2-0/SKILL.md) | 11 |
| AAA_游戏QA与发布评审推理 | [aaa-game-qa-release-review-v1-1-0](https://github.com/yedan1122/aaa-skills/tree/b66e6b69e89023716e7f7ac7de7f8ec947ee7429/skills/aaa-game-qa-release-review-v1-1-0) | [aaa-game-qa-release-review-v1-2-0](../../skills/aaa-game-qa-release-review-v1-2-0/SKILL.md) | 26 |

## 文件与图标

七个包共 87 个文件，其中 73 个非图标文件、14 个正式图标文件。逐项核对源包与仓库副本。仓库额外保留六个既有历史图标，沿用原文件名，不作为当前展示入口。Three.js AAA VFX Builder 保持原快照、授权及图标不变。

- [七个版本包及逐文件 SHA-256](2026-12-13-aaa-seven-update.manifest.json)
- [所有八套图标及历史资源的路径、SHA-256 与旧路径](../icons/aaa-icons-v1-eight.manifest.json)

## 改动与使用范围

- 游戏研发把可选路径、失败恢复、资源供需、跨系统替代和商业假设落实到原型设计。
- 美术指导将事前预判、学习与揭晓分开，考虑不同观看位置和系列外观价值。交互设计区分不同入口、误触与恢复。音频比较设备与同场声部条件下的误听方向。
- 工程推理比较负载构成、尾部风险和资源争用。专业推理转化补充跨领域类比的失效条件与反事实对照。
- 游戏 QA 在同一决策中对齐呈现、误判与实际受理，新增 [逐次判断工具与样例](../../skills/aaa-game-qa-release-review-v1-2-0/references/cue-tool.md)。

## 检查与局限

使用 Python 3.12 和 PyYAML 6.0.3。仓库结构检查覆盖全部 8 个 Skill。QA 的 21 项本地测试均通过，覆盖帧统计、玩家分群和逐次提示判断，包括错误方向、观察缺失与零分母。可在[当时的仓库版本](https://github.com/yedan1122/aaa-skills/tree/888270357cbc70eef9508e032feb8d8d383a804b)根目录复跑。

```bash
python3 scripts/validate_skills.py
python3 -B -m unittest discover -s skills/aaa-game-qa-release-review-v1-2-0/tests -p "test_*.py" -v
```

这些检查覆盖文件组织、资源完整性和离线工具行为。没有在本次迁入中验证客户端安装、真人游戏表现或经营效果。工程包中的历史记录仍只对应旧版。八项状态均保留为 `experimental`。
