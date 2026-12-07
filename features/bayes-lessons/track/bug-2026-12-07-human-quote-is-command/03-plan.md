---
stage: plan
seq: 3
status: done
started_at: 2026-12-07
ended_at: 2026-12-07
---

# track · plan · bayes-lessons · bug-2026-12-07-human-quote-is-command

## 产物

| 节 | 已写 |
| --- | --- |
| arch | 一个纯函数 `command_only(quote)`：去掉 `/…` 开头的词（斜杠命令、路径）后，没有字母、数字、汉字就算只有命令。`build_source` 的 human 分支、`cmd_template` 的 approve、`cmd_doctor` 共用 |
| dependency | 无新依赖 |
| solution | note / approve 拒收 `human-quote-is-command`；doctor 加 `human_quote_command`，列出未撤回的借名石头，提示用 `--retracts` 或另记 |
| steps | 1 红 keep → 2 改 bayes.py → 3 绿 → 4 SKILL 拒绝原因表补一行 |

## 测试计划

### once

| # | 探测什么 | 手段 | 记在哪 | 不入库 |
| --- | --- | --- | --- | --- |
| 0 | 改码前复现 | 临时仓库 `note --human --quote "/flow-rsi"` | `04-build.md` | 是 |

### keep

| # | 锁什么 | 文件 | 跨边界？ |
| --- | --- | --- | --- |
| 1 | `/flow-rsi`、`/new_bug_fix 、/Users/x/SKILL.md` 拒收；`测试 用 /a/b.md 来理解` 照收；approve 同样拒收 | `test_bayes_lessons_unit.py` | 否 |
| 2 | 门闩之前写进 brain.jsonl 的借名石头 → 新进程 doctor 报出；撤回后不再报 | `test_bayes_lessons_regression.py` | 是：写盘 → 进程退出 → 新进程 |

e2e：无 DOM，N/A。

## Gate out

- [x] keep 清单对应 acceptance 两条
- [x] regression 写清边界
- [x] e2e 标 N/A
