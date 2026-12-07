---
stage: review
seq: 6
status: done
started_at: 2026-12-07
ended_at: 2026-12-07
---

# review · `--human` 的原话只是一个命令

| 面 | 结论 | 备注 |
| --- | --- | --- |
| security | 过 | 不读新文件、不联网；doctor 只读 |
| quality | 过 | 规则只认「去掉 / 开头的词后有没有字」，不猜语义。挡不住「她没说过但像一句话」的借名，这一类仍靠 SKILL 的不借名和人看 |
| performance | 过 | 无新全库扫描以外的开销 |

| 问 | 答 |
| --- | --- |
| regression 真跨边界？ | 是：子进程写盘后退出，新子进程 doctor |
| once 混进默认套件？ | 否 |
| skip / 放宽断言？ | 否。原有 `"y"`、`"w"` 这些 human 原话照收，没有改旧断言 |
