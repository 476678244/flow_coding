---
stage: classify
seq: 1
status: done
started_at: 2026-12-07
ended_at: 2026-12-07
---

# track · classify · bayes-lessons · bug-2026-12-07-human-quote-is-command

## Gate in

- [x] 已读 Soul · Agents · [features/Index.md](../../../Index.md)
- [x] 已问：更少更准，还是管子加粗？更准：只收真是她说的话，不加新命令

## 字段

| 项 | 值 |
| --- | --- |
| type | bug |
| complexity | S |
| urgency_priority | P1（Nicole 柜是 agent 判断她的先验；借名一条就污染一次 recall） |
| ROI | 成立：一个出处检查 + 一个 doctor 字段，挡住一类借名 |

| 可见即可续 | 答 |
| --- | --- |
| 人看见什么 | 投资库 `index.html` 和 `recall --tag Nicole` 里一块 `Nicole/纠正`，出处写着她的原话「/flow-rsi」 |
| 看见之后下一步 | 下一轮 agent 把它当她纠正过 agent 的话来用；她自己翻库，看见一句她没说过的纠正 |
| 哪条边界会丢状态 | 进程退出、换会话：写的时候知道是 agent 自查，下次 recall 只剩 `source.type=human` |

## 测试（本段无）

## Gate out

- [x] 上表填完
- [x] ROI 成立
- [x] 下一跳已写

下一跳：define

## Blockers

无
