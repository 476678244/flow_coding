---
stage: deliver
seq: 8
status: done
started_at: 2026-12-07
ended_at: 2026-12-07
---

# deliver · `--human` 的原话只是一个命令

| 洞 | classify → deliver | keep | 命令 |
| --- | --- | --- | --- |
| `--human --quote "/flow-rsi"` 被收进 Nicole 柜 | 八段 done | `test_bayes_lessons_unit.py` 3 个用例（7 条）· `test_bayes_lessons_regression.py::test_borrowed_human_quote_written_before_the_gate_is_reported_after_restart` | `.venv/bin/python -m pytest features/bayes-lessons -q` → 69 passed（含学习层补的 sibling keep `test_discussed_quote_that_is_only_a_command_does_not_open_the_gate`） |

| 项 | 写什么 |
| --- | --- |
| 改了 | `skills/bayes-lessons/scripts/bayes.py`（`command_only`、note、template approve、doctor）· `skills/bayes-lessons/SKILL.md`（拒绝原因表、doctor 一行、不借名一句）· 本夹两份 test |
| once | 真库 doctor：投资库报出 f-cbed47，flow_coding 0 块。**未当门闩** |
| 人怎么验 | 1. 任一启用库跑 `bayes.py note --tag Nicole/纠正 --grows agent --claim x --human --quote "/flow-rsi"`，看到 `human-quote-is-command`。2. 投资库跑 `bayes.py doctor`，`human_quote_command` 里有 f-cbed47。3. 跑上面的 pytest |
| 未做 | 投资库 f-cbed47 没有撤回：撤回要换成一块该在的石头，而那块 agent 自查在投资库的柜子里没有合适的位置，等 Nicole 定。没 commit |
| product design thinking | 只挡最确定的一类（只有命令）。不做语义判断，宁可漏放也不误杀她的真话 |
