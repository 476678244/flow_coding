---
stage: define
seq: 2
status: done
started_at: 2026-12-07
ended_at: 2026-12-07
---

# define · `--human` 的原话只是一个命令，也被收进了 Nicole 柜

1. Symptom：2026-12-07 投资库 `.bayes_lessons/brain.jsonl` 的 f-cbed47，柜子 `Nicole/纠正`，出处 `{"type": "human", "quote": "/flow-rsi"}`。claim 写的是 agent 自己拿原料查出的漏，她那一轮只敲了 /flow-rsi。脚本收下了。
2. Broken next step：下一轮 `recall --tag Nicole` 倒出这块，agent 把它当她说过的纠正来重算；她翻库时看见一句她没说过的话。agent 的自查借了她的名。
3. Boundary：进程退出、换会话。写的那一刻知道是 agent 自查，之后库里只剩 `source.type=human`。
4. Acceptance after fix：看得见的一块 Nicole 柜石头 → 跨过进程退出、新会话 → 仍能当她说过的话来用。`--human --quote` 去掉命令和路径之后没有一个字，拒收 `human-quote-is-command`；`template --approve --quote` 同样拒收；库里已有的这类石头，`doctor` 报在 `human_quote_command`。
5. Coverage gap：`build_source` 的 human 分支只查非空和长度。所有 `--human` 的 keep 用的是 `"y"`、`"w"`、`"原话 0"`，锁住的是「有一个字符串就算她的话」。没有一条 keep 问「这是不是一句话」。`doctor` 只查出处丢没丢、挪没挪，不查 human 出处像不像她说的。

Root cause：门槛把 `--human` 这个开关当成了她说过的证据，只检查字符串的形状，没检查里面有没有话。

## 产物

| 产物 | 路径 | 有 / 无 |
| --- | --- | --- |
| 洞的合同 | 本文件 | 有 |
| acceptance | `features/bayes-lessons/acceptance.md` 追加两条 keep（未勾） | 有 |
| demo html | 无 DOM 改动 | skipped |
| 出洞夹 notes | `features/bayes-lessons/notes.md` 一行 | 有 |

## 测试（只点名）

| 类 | 将锁什么 | 将落在哪 |
| --- | --- | --- |
| keep · unit | `--human` / `template --approve` 只有命令或路径时拒收；夹着命令的真话照收 | `test_bayes_lessons_unit.py` |
| keep · regression | 库里已有的借名石头 → 进程退出、新进程 `doctor` → 报出来 | `test_bayes_lessons_regression.py` |
| once | 本段不做 | — |

## Gate out

- [x] 合同句同一句出现在本文件与 acceptance
- [x] acceptance 条目标了 keep，且一条跨边界
- [x] 未把愿望标 ✅
