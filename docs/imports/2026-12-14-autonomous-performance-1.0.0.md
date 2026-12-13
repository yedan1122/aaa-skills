# 自主性能优化 1.0.0 · 2026-12-14

从活动安装目录迁入 [AAA_自主性能优化_v1.0.0](../../skills/aaa-autonomous-performance-optimization-v1-0-0/SKILL.md)。展示名和版本取自客户端配置与正文标题，目录标识与源包的 `name` 一致。归入工程研发，状态为 `experimental`。本次仅新增这一项，[迁入前的九项](https://github.com/yedan1122/aaa-skills/tree/1a2936b303d7ec234aa3ad6ad9dcf1f918d36dcd/skills)保持原样。

## 文件与图标

- 源包和仓库包均有 9 个文件。入口、客户端配置、两份参考、比较脚本及报告模板共 6 个文件逐字节一致。详见[逐文件 SHA-256](./2026-12-14-autonomous-performance-1.0.0.manifest.json)。
- 仓库 `assets/icon.svg` 使用源包的 `assets/icon-aaa-v1.svg`，保留原 128 px PNG。安装源的默认闪电另存为 `assets/icon-legacy-before-aaa-v1.svg`。这次迁入不改变客户端显示。
- [十款图标清单](../icons/aaa-icons-v1-ten.manifest.json)包含新图标映射与原有 26 个图标文件的校验值。

## 验证范围

在 Linux、Python 3.12.16 和 PyYAML 6.0.3 环境下，从仓库根目录执行 `python scripts/validate_skills.py`，10 项通过。另用[比较脚本](../../skills/aaa-autonomous-performance-optimization-v1-0-0/scripts/compare_runs.py)核对以下输入。格式和统计假设见[测量方法](../../skills/aaa-autonomous-performance-optimization-v1-0-0/references/measurement.md)。

| 输入 | 预期及结果 |
| --- | --- |
| 40 组本地脚本用例 | 全部通过。覆盖改善与回退、目标跨线、独立与配对采样、单位或计时边界不一致、资源超限、校验失败、样本不足及无效输入。 |
| 合成订单导出，含数量为零的记录 | 初次试用时，候选只输出 1,098 条，漏掉编号 1023 的订单。尽管耗时更短，验收仍拒绝该版本。 |
| 修复后的同一批 1,099 条合成订单 | 先核对完整输出，随后按 20 组配对记录重新计算。从解析完成到 CSV 关闭，两版中位数约为 81.07 ms 和 1.07 ms。仓库脚本的比较结果与安装版一致。 |

样本来自独立的本地练习程序。迁入时复算既有数据，未重跑整套计时。临时测试程序与原始数据未入库。上述差异只描述该合成负载，两版程序分别采用重复扫描与一次汇总，不能用于预测真实项目收益。未验证跨设备兼容性、长期负载和并行调度，尚未取得用户对实际项目表现的确认。
