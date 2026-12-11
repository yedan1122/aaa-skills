# 证据、预注册与变更记录

## 1. 结论状态

| 状态 | 含义 |
|---|---|
| VERIFIED | 有直接、可复核证据支持 |
| OBSERVED | 在特定材料或条件下观察到 |
| MEASURED | 有明确测量方法、单位和条件 |
| INFERRED | 根据证据推导，仍可能存在其他解释 |
| HYPOTHESIS | 待验证假设 |
| PROPOSED | 为自身项目提出的方案 |
| UNKNOWN | 当前证据不能判断 |
| NOT_TESTED | 尚未执行测试 |

## 2. 预注册记录模板

```yaml
registration:
  id: "TEST-001"
  version: 1
  target_build: ""
  created_before_test: true

question: "本轮究竟要回答什么？"
hypothesis: "预期会发生什么？"

conditions:
  environment: ""
  participants_or_runs: ""
  inclusion_exclusion: ""
  procedure: ""

metrics:
  - name: ""
    unit: ""
    numerator: ""
    denominator: ""
    window: ""
    threshold: ""

missing_data: "如何标记缺失，不将其伪装为零或失败"
stop_rule: ""
acceptance: ""
evidence_locations: []
```

## 3. 结果报告

每个指标至少记录：事前标准、实际结果、数据来源、缺失情况、偏差和限制。

如果测试后提出新标准：
- 保留原注册与原结果；
- 新标准使用新版本；
- 标记为事后分析或下一轮计划；
- 不把旧测试结果改写为按新标准事前通过。

## 4. 因果谨慎

四象限、成功率、机制使用次数和单局胜负是整理观察的工具，不会自动证明原因。缺失数据、未触发、触发不足、规则错误和测试无效必须分开记录。
