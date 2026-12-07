---
stage: verify
seq: 5
status: done
started_at: 2026-12-07
ended_at: 2026-12-07
---

# verify · `--human` 的原话只是一个命令

```bash
.venv/bin/python -m pytest features/bayes-lessons -v --tb=short
```

| 项 | 结论 | 证据 |
| --- | --- | --- |
| unit | 绿 | 本洞 7 条 + 原有全部 |
| regression | 绿 | `test_borrowed_human_quote_written_before_the_gate_is_reported_after_restart`：写盘 → 新进程 doctor |
| acceptance 对照 | 已写进 `acceptance-report.md` | 69 passed（含学习层补的 sibling keep `test_discussed_quote_that_is_only_a_command_does_not_open_the_gate`） |

once：真库 doctor 只当方向，未当门闩。
