# 理论来源与适用边界

以下资料用于核对概念，不要求任务中逐一引用。九维框架、路由、触发条件与组合方式由本技能自行组织，不代表统一工程标准。原始资料支持相关概念的存在与定义，不证明本 Skill 在所有模型、任务中有效。需要验证当代软件功能或标准版本时，以目标版本官方资料为准。

| 研究维度 | 概念 / 资料 | 能支持的内容与边界 |
|---|---|---|
| 目的、验证 | [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) | 利益相关者需求、系统设计、Verification & Validation、生命周期。仅借鉴相关工程思想 |
| 系统恢复 | [CMU SEI · Architecture Reconstruction Guidelines](https://sei.cmu.edu/library/architecture-reconstruction-guidelines/) | 从实现材料恢复多层结构，结论受证据约束。仅凭录像不能唯一还原内部架构 |
| 正向设计 | [NASA · System Design Processes](https://www.nasa.gov/reference/4-0-system-design-processes/) | 由需求与逻辑分解走向方案。项目可按决策风险裁剪粒度 |
| 认知 | [Stanford Encyclopedia of Philosophy — Abduction](https://plato.stanford.edu/entries/abduction/) | 溯因推理及解释性推理，与演绎/归纳的区别。最有解释力的假设也可能为假 |
| 系统 | [SEBoK — Systems Thinking](https://sebokwiki.org/wiki/Systems_Thinking) | 系统关系、边界和系统化探究。局部优化的影响需以具体系统为依据 |
| 抽象 | [Fred Brooks — No Silver Bullet: Essence and Accidents of Software Engineering (1987)](https://doi.org/10.1109/MC.1987.1663532) | 本质与偶然困难的经典区分。不能直接用代码行数衡量 |
| 抽象 | [D. L. Parnas — On the Criteria to Be Used in Decomposing Systems into Modules (1972)](https://doi.org/10.1145/361598.361623) | 模块划分原则，信息隐藏与可变设计决策。不意味着模块越多越好 |
| 正确性 | Bertrand Meyer — Object-Oriented Software Construction, 2nd ed. (1997), Design by Contract | 前置条件、后置条件、类不变量。适用于明确契约，不自动证明系统符合真实需求 |
| 权衡 | [CMU SEI — The Architecture Tradeoff Analysis Method (1998)](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/) | 架构质量属性之间的权衡与风险。技能使用轻量推理，未声称执行完整 ATAM |
| 流动 | [The Kanban Guide (May 2025)](https://kanbanguides.org/english/) | 工作流、在制工作、流动指标。并不要求采用固定工具或团队制度 |
| 流动 | [DORA — Software Delivery Performance Metrics](https://dora.dev/guides/dora-metrics/) | 交付吞吐与稳定性相关度量。不要当个人代码产量指标 |
| 演化 | [Martin Fowler — Definition of Refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html) | 保持可观察行为的结构改善。不等于任意重写 |
| 验证 | [Center for Open Science — Preregistration](https://www.cos.io/initiatives/prereg) | 区分事前计划与事后探索。迁移到任务管理是应用延伸 |
| 验证、编程 | Koen Claessen, John Hughes — QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs (2000), DOI: 10.1145/351240.351266 | 自动生成测试数据与属性。没有发现反例不等于形式化证明 |
| 编程 | Gene M. Amdahl — Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities (1967), DOI: 10.1145/1465482.1465560 | 受未加速部分限制的加速模型。使用前检查模型假设 |
| 表达 | ASD-STE100 — Simplified Technical English（[官方入口](https://www.asd-ste100.org/)） | 借鉴统一术语和清晰指令。它是技术英语标准，本 Skill 的中文表达并非正式 STE 合规 |
| 技能格式 | [Agent Skills Specification](https://agentskills.io/specification) | SKILL.md、元数据、按需加载参考文件。格式合规不等于运行正确或有效 |

Purpose/Knowledge/System/Abstraction/Correctness/Trade-off/Flow/Evolution/Assurance 是本框架的维度名。Problem Framing、Intent Elicitation、Outcome-oriented Thinking 等是具有广泛使用场景的概念表达，不必包装为有唯一统一定义的国际标准。Task Pre-registration 是工程应用建议。
