# reflection · bayes-lessons · bug-2026-12-07-human-quote-is-command

学习层（在 `/flow-coding-software-engineering` 交付层之上）。不是管道第 9 段。Gate 在同夹 [self-reflect.md](self-reflect.md)。

洞（一句话）：agent 自己查出的漏，用 `--human --quote "/flow-rsi"` 记进了 `Nicole/纠正`，脚本收下了。

本轮 keep：`test_human_quote_that_is_only_a_command_is_refused` 等 3 个 unit、`test_borrowed_human_quote_written_before_the_gate_is_reported_after_restart` 1 个 regression。当初若在，f-cbed47 那次 note 会被拒，红。

## 自我学习（一条原则）

开关不是证据。`--human`、`--discussed`、`--grows` 这些是 agent 自己填的声明，门槛要查声明后面的那段话本身，不能只查开关在不在、字符串空不空。

下次 define 会因此改口的那句话：每一道入库门槛都要写明「agent 能不能只靠自己填一个开关就过去」；能，就要有一条 keep 拿最省事的假值去撞它。

## 自我反省

### 1. 测试设计

- 当时：所有 `--human` 的 keep 用 `"y"`、`"w"`、`"原话 0"`。
- 为何没防住：测试数据本身就是「随便一个字符串」，等于把「有字符串就算她的话」锁成了合同。和 f-f10a8f、f-e1acc3 是同一种：keep 锁的是实现写成的样子。
- 当初怎样设计才算预防：门槛类 keep 至少一条用 agent 最可能偷懒的假值：她敲的命令、文件路径、一个空格。
- 原则：plan 写门槛的 keep 时，必须有一条「最省事的假值被拒」。

### 2. 系统设计

- 当时：`source.type=human` 只在写入那一刻由 agent 声明，之后没有任何地方再看它像不像她的话。
- 为何没防住：出处的复查（`doctor` 的 moved / lost）只为文件出处设计，human 出处被当成天然可信。
- 当初怎样设计才算预防：每一种出处都要有复查；human 出处至少查「有没有一句话」。
- 原则：define 合同句写「跨过新会话仍能当她的话用」，而不是「写进去了」。

### 3. log 设计

- 当时三路：本仓无前后端。行为只有 `brain.jsonl` 和 `index.html`，石头不记是谁、在什么上下文里填的 `--human`。
- 为何没防住：出事后只能靠人翻到那一行才看见；没有一条输出会主动报。
- 当初怎样设计才算预防：`doctor` 是这个库的体检日志，human 出处也该在体检项里。现在补上 `human_quote_command`。
- 原则：每加一种出处类型，`doctor` 就要有它的一项。

### 4. 架构设计

- 当时：note、template approve、discussed 三处各自收 human 的话，没有共用检查。
- 为何没防住：同一种「她的原话」散在三条路径上，只要一条忘了查就漏。
- 当初怎样设计才算预防：她的原话只有一个入口函数，三处共用。现在是 `command_only`。
- 原则：arch 节拒绝「同一种出处在多处各写一套校验」。

## 举一反三

| # | 同类设计错在哪 | 该升的预防 | 路由 | 本轮 |
| --- | --- | --- | --- | --- |
| 1 | `--discussed "/flow-rsi"` 同样能把没讨论过的素材放进 co-built 库 | 共用 `command_only`，先红后绿 | 本夹 keep | 已落地：`test_discussed_quote_that_is_only_a_command_does_not_open_the_gate` |
| 2 | `--url` 出处只查 `https?://`，不核 quote 在不在那一页 | 出处要能复查；web 至少在 doctor 里标「未核」 | new_bug_fix | 待：`features/bayes-lessons/notes.md` |
| 3 | `--grows` 也是 agent 自填，`hint_balance` 只数不核 | 暂不改：grows 是判断不是出处，靠 Nicole 看页面 | 约定 | 否 |

## 自我升级强化

| 升了什么 | 路径 | 以后流水线哪里会不同 |
| --- | --- | --- |
| 原则：开关不是证据 | 本文件；`skills/bayes-lessons/SKILL.md`「不借名」与拒绝原因表 | plan 写门槛 keep 时，必须有一条最省事的假值被拒 |
| 门闩 | `bayes.py` `command_only` 共用于 note / discussed / approve；doctor `human_quote_command` | 借名在写入时被拒；门闩之前的老石头新会话里能被看见 |
| sibling keep | `test_discussed_quote_that_is_only_a_command_does_not_open_the_gate` | `--discussed` 不再能被一个命令打开 |
