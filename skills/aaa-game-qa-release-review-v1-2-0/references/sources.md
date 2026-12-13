# 方法出处与核实边界

- [ISTQB 游戏测试 CT-GaMe](https://istqb.org/certifications/certified-tester-game-testing-ct-game/) 与 [基础级教学大纲 v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) 用于核对游戏测试范围、状态、边界和决策表方法。[ISO/IEC 25010 产品质量模型公开摘要](https://www.iso.org/standard/78176.html) 用于校核软件质量维度，引用公开摘要不能签发符合性结论。
- [Hunicke、LeBlanc 与 Zubek 的 MDA 原文](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/) 提供规则、运行动态与体验的双向视角。可依此提出多种可检验的解释。
- [Chen 等关于变形测试的综述](https://i.cs.hku.hk/~tse/Papers/2010s/hlmtCSUR.html) 和 [NIST 组合测试](https://www.nist.gov/publications/combinatorial-testing?pub_id=910001) 分别用于构造多次运行之间的关系、压缩多因素覆盖范围。
- [Android 游戏慢会话](https://developer.android.com/games/optimize/vitals/slow-session?hl=en) 与 [Unity 2022.3 构建设置](https://docs.unity3d.com/cn/2022.3/Manual/BuildSettings.html) 用于区分平台测量口径、诊断构建和交付配置。
- [Games User Research 试玩观察](https://gamesuserresearch.com/find-usability-issues-in-games-with-playtests/) 与 [研究方法选择](https://gamesuserresearch.com/choose-the-right-playtest-method/) 用于匹配研究问题与行为证据。[Xbox XAG 103](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103) 提供关键信息多感官传达参考。
- [Google SRE 小范围发布实践](https://sre.google/workbook/canarying-releases/) 用于思考版本归因、分组和异常处置。具体能否分批开放，取决于游戏的分发、配置与数据恢复能力。

## 应用时的取舍

这些出处用于校准方法。常规任务不依赖联网。涉及具体版本行为、当前平台要求、费用或合规时，核对与项目匹配的一手资料及适用范围，再保留链接、文档版本和依据。无法核对时明确未知，不把旧材料包装成现行要求。

本包提出的时间窗口口径、四类发布建议与测试组合是应用方法。设备预算、抽样数量、可接受损失、平台门槛和决策权限取自具体项目。示例中的数值不可继承为默认标准。

## 行为、分层、经济与实验的选用依据

- [PXI 体验构念](https://playerexperienceinventory.org/instrument) 将控制、目标理解、反馈、视听与掌控感等分开测量。[认知负荷实践指南](https://education.nsw.gov.au/about-us/education-data-and-research/cese/publications/practical-guides-for-educators/cognitive-load-theory-in-practice) 适用于分析学习时的工作记忆负担，不能代替全部游戏体验评审。
- [费米估算课程材料](https://www.cmu.edu/swartz-center-for-entrepreneurship/assets/connects-fall-2024/measurement-blattberg.pdf#page=23) 用于资料不足时的数量级分解。[全概率公式](https://www.probabilitycourse.com/chapter1/1_4_2_total_probability.php) 用于互斥且完整的分支加权。两者不提供本项目的真实概率。
- [队列分析](https://docs.devtodev.com/reports-and-functionality/project-related-reports-and-fuctionality/smart-view/cohort-analysis) 与 [ARPU 和 ARPPU 口径](https://support.appsflyer.com/hc/en-us/articles/360000732237-AppsFlyer-Knowledge-Base-glossary) 用于对齐统计对象。[两部模型](https://pmc.ncbi.nlm.nih.gov/articles/PMC6056585/) 提供将零值与正值金额分开分析的思路，不能跨行业照搬分布和系数。
- [游戏购买动机研究](https://www.sciencedirect.com/science/article/pii/S0747563216307865) 与 [社交游戏中的同伴影响](https://www.sciencedirect.com/science/article/abs/pii/S0167923621002219) 用于提出互相竞争的价值解释。问卷或单款游戏的结果不能直接确定某个玩家动机。
- [Machinations 资源建模](https://machinations.io/docs/framework-basics)用于梳理来源、存储、转移和消耗。游戏资源数量与现金收入分账，账面守恒不保证玩家觉得值得。
- [King 随机定价实验的表 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4941432/) 说明基期分层可能揭示总体均值隐藏的不同效果。不得外推为本项目折扣或付费层级标准。
- [Microsoft ExP 实验前](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/)、[实验中](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/)与[实验后](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/)分别供核对假设、随机单位与功效，检查分配和护栏，复核总体增量和可重复性。

四象限、决策示例和本地统计工具用于辅助提问与核账，均不能独立证明因果、用户动机或长期收益。
