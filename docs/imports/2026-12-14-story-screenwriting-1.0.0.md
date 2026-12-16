# 故事与剧本创作推理 1.0.0 · 2026-12-14

在「故事与编剧」分类中新增 [AAA_故事与剧本创作推理_v1.0.0](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-story-screenwriting-reasoning-v1-0-0/SKILL.md)。状态为 `experimental`。版本取自正式标题及客户端展示名。使用时可从一段生活观察、已有场面、人物抉择或玩家动作开始。创意和人物、观众预期与改稿、影视与剧集、交互叙事四份资料按需读取。

## 迁入范围

- 从已启用版本读取 9 个文件。入口、客户端配置和四份参考逐字节迁入。见[逐文件清单](./2026-12-14-story-screenwriting-1.0.0.manifest.json)。
- 仓库以定制场记板为 [icon.svg](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-story-screenwriting-reasoning-v1-0-0/assets/icon.svg)，保留 [128 px PNG](https://github.com/yedan1122/aaa-skills/blob/88e4a83d767ab2233d84aa43a0f2164932884bbb/skills/aaa-story-screenwriting-reasoning-v1-0-0/assets/icon-aaa-v1-128.png)。安装源保存后自动指定铅笔预设，显式指定自定义资源路径后仍恢复预设。仓库将铅笔保存为 `assets/icon-legacy-before-aaa-v1.svg`。详见[图标映射](../icons/aaa-icons-v1-eleven.manifest.json)。
- 与[迁入前版本](https://github.com/yedan1122/aaa-skills/tree/53d352d3b742ed2f7dfeb104169f8a312b73b563/skills)核对原有 10 项的 29 个图标文件。Linux、Python 3.12.16、PyYAML 6.0.3 环境执行 `python3 scripts/validate_skills.py`，11 项通过结构检查。

## 四项独立试写

在 ChatGPT 工作环境中，用四个独立上下文分别显式读取同一版入口与按需参考。以下保留题意、可检查的要求和输出节选。试写时使用的正文及四份参考与迁入版本一致。

| 输入与约束 | 观察到的结果 |
| --- | --- |
| 即将停播的电台，父女录最后一条报时。父亲反复念错女儿名字。女儿明早离开，300 字内，禁用旁白、回忆或独白。 | 选择“乐”的两种读音。女儿确认清晨约车，录音时接过自己的名字。红灯灭后，父亲又把名字念错，她应了一声“哎”。分别用动作和称呼表现离别。 |
| 菜市场代排者进入一条去向不明的队伍。写三个方向，展开其中一个，三集内收尾。 | 给出环形队伍、穿指定雨衣的替身、排队找回失物三条路线。《往前传》从卖号发展到出售人流经过摊位的路线，最后本人登记的期限迫使主角公开真相，替鱼贩看摊。 |
| 天文台最后一班夜，只能转镜、按一次快门，天亮离场。只存是否拍过，允许跳过留言，次日合流。 | 《半格》用胶布上的旧提示和新字“修好了”传达关系。次日曝光栏显示 0 或 1，均在报修栏引出同一句“真没往下坠？”。给出了可交接的纸面路径。 |
| 缩短弹丸首次命中后的分裂说明，保留变量，按一个字符计入，总长至多 18 个字符。 | 仅交付“弹丸首次命中敌人后分裂为{count}枚小弹丸。”按约定含标点计 18 个字符。 |

这些样例检验了指定产物和约束的遵循情况。未做无技能基线对照、演员围读、真人观众调研、游戏引擎接入或跨客户端验证。用户尚未评价试写效果。
