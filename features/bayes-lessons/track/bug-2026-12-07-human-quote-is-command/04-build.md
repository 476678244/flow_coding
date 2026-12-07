---
stage: build
seq: 4
status: done
started_at: 2026-12-07
ended_at: 2026-12-07
---

# build · `--human` 的原话只是一个命令

## once

| # | 何时 | 做了什么 | 证据 | 不入库 |
| --- | --- | --- | --- | --- |
| 0 | 改码前 | 投资库 brain.jsonl 里 f-cbed47：`"source": {"type": "human", "quote": "/flow-rsi"}`，柜子 `Nicole/纠正` | 原库那一行 | 是 |
| 1 | 改码后 | 真库跑 `doctor`：投资库 28 块里报出 f-cbed47 一块；flow_coding 36 块报 0 块；仓库外临时库 `note --human --quote "/flow-rsi"` → `human-quote-is-command` | 本轮对话输出 | 是 |

## keep

| # | 文件::用例 | 先红 | 实现触点 | 后绿 | 跨边界 |
| --- | --- | --- | --- | --- | --- |
| 1 | `test_bayes_lessons_unit.py::test_human_quote_that_is_only_a_command_is_refused`（5 个参数） | 5 failed：`assert (0 == 2)`，脚本收下了 | `bayes.py` `command_only` · `build_source` | passed | 否 |
| 2 | `test_bayes_lessons_unit.py::test_human_quote_with_a_command_inside_is_still_her_words` | passed（改前改后都该收，防误杀） | 同上 | passed | 否 |
| 3 | `test_bayes_lessons_unit.py::test_template_approve_refuses_a_bare_command` | failed：`assert (0 == 2)` | `cmd_template` | passed | 否 |
| 4 | `test_bayes_lessons_regression.py::test_borrowed_human_quote_written_before_the_gate_is_reported_after_restart` | failed：`KeyError: 'human_quote_command'` | `cmd_doctor` | passed | 是：写盘 → 进程退出 → 新进程 doctor；撤回后再开进程不再报 |

```
$ .venv/bin/python -m pytest features/bayes-lessons -q -k "human_quote or borrowed or bare_command"
7 failed, 1 passed            # 改码前
8 passed                      # 改码后
```

## 自检

| 项 | 结论 |
| --- | --- |
| 简化 | 一个纯函数三处共用；不加新命令、不加新字段到石头 |
| fail fast | 拒收时不写盘（unit 断言 brain.jsonl 不存在）；doctor 只报，不改库 |
| 性能 | doctor 多一次线性扫描 |
