---
stage: QA_Check
seq: 7
status: done
started_at: 2026-12-07
ended_at: 2026-12-07
---

# QA_Check · `--human` 的原话只是一个命令

| 套件 | 命令 | 结果 |
| --- | --- | --- |
| 本夹 unit + regression | `.venv/bin/python -m pytest features/bayes-lessons -v --tb=short` | 69 passed（含学习层补的 sibling keep `test_discussed_quote_that_is_only_a_command_does_not_open_the_gate`） |
| 全库 | `.venv/bin/python -m pytest features -q --tb=short`（本仓没有 `tests/`） | 69 passed |
| e2e | 无 DOM | N/A |

once：浏览器未做，无 DOM。真库 doctor 记在 04，未勾验收。

- [x] `acceptance.md` 本洞两条 keep 已勾
- [x] 夹内 Index 已落地
