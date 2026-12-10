---
name: flow-team
description: >-
  A method for how the agent splits and assigns work: give each piece one role matched to
  the kind of thinking it needs, instead of handing the whole job to one pass. Five roles in
  a fixed order: 发散 (telescope: wild ideas and black swans, no accountability), 收敛
  (microscope: narrow to a few researchable paths), 战略 (risk first: stages, right/wrong
  markers, where to stop, how much can be lost), 战术 (sequencing, the numbers, fine
  control; turn the knob up only after the curve is smooth), 执行 (follow the plan, no
  second thoughts, pull the trigger). A 抬头看路 checkpoint between 战术 and 执行 is the only
  way to change a plan once it has started, and it needs evidence. Sixty points per role is
  enough. Each role is its own pass with its own inputs, product and limits; roles hand off
  through a team card on disk, not memory. Two uses: turn an idea into execution, or put an
  existing plan through all five roles. Works for investment and coding; on code it overlays
  the delivery stages and is not a new pipeline. Use when the agent splits or assigns work,
  or when the user says flow-team, 分工, 按性格分工, 角色, 点子怎么变成执行, or
  几种角色过一遍方案.
---

# /flow-team · 按性格分工

拆活时，先问这一块要哪一种脑子，再派。不要把整件事交给一个最能干的 pass 一口气干完。

这不是交付八段里的一段，也不是第十条管道。它是 agent 分配任务时的方法论：拆活有脉络，每块活有一个角色，对的角色干对的事。

## 一、五格加一个检查点

| 格 | 脑子 | 干什么 | 不干什么 | 导向 | 交什么 |
|----|------|--------|----------|------|--------|
| **发散** | 望远镜：跳跃、敢想 | 狂野的点子、黑天鹅、别人不敢想的 | 不算账，不考核，不背后果。别的格不喷它 | 不管风险 | 点子清单 |
| **收敛** | 显微镜：收拢、可研究 | 挑出最可能的几个，问万一是真的会怎么实现、有几条路 | 不算结果，不定计划 | 两头都想 | 两三条可研究的路，以及砍掉其余的理由 |
| **战略** | 看全局、重风险 | 分阶段，定每阶段的目标、对和不对的标志、在哪停。先把曲线收成不太会输 | 不微操 | **风险导向** | 阶段表、对错标志、停点、最多能输多少 |
| **战术** | 看细节、敢进攻 | 在战略的框里排先后、算账、做敏感性和横向比、微操。曲子练熟了再旋旋钮 | 不改框。最容易埋头不看路 | 框内进攻 | 执行单：先做什么、做多少、什么条件下做 |
| **执行** | 照单、坚决 | 照执行单办，半道不犹豫，最后扣扳机 | 不临场改单，不加戏 | 照单 | 记录：做了什么、哪天、多少 |
| **↺ 抬头看路** | 抬头看局面 | 在战术和执行之间提醒：出现了计划没想到的变化 | 不直接改计划，只供参考 | — | 一条：什么变了、证据、建议停 / 继续 / 回哪一格 |

## 二、分配规则

1. **先认格，再派。** 每块活先问它要哪一格，一块活只戴一顶帽子。同一个 pass 一边发散一边评判，点子会被当场掐死；一边定战略一边执行，计划会在临场被改乱。
2. **六十分就够。** 不追求一个最强的 pass 包办，也不把某一格磨到满分才交接。格派对了，比单格做得最强更重要。
3. **顺序不倒，不急着算。** 顺序是发散 → 收敛 → 战略 → 战术 → 执行。先算了，后面每一步都会被那个数带着走。所以发散格和收敛格看不到草案里的数字，也看不到用户已有的方案，算账留到战术格。
4. **每格看见的东西不同。** 发散看背景和过去的故事；收敛看点子清单；战略看两三条路；战术看战略栏；执行只看执行单。上游的草稿不往下游传。能开子 agent 就一格一个；不能开，就按格分 pass，每个 pass 开头写明这一格是谁、能看什么、交什么。
5. **交接靠卡，不靠记忆。** 每格把产物写进同一张卡（[templates/team-card.md](templates/team-card.md)），下一格只读卡。换了会话、清了记忆，卡还在，事情就能接着做。
6. **问对格。** 还没启动时有疑问，回发散格、收敛格去问；已经启动了，问战术格和执行格：照单该怎么做。
7. **启动后只有抬头看路能改计划，而且要带证据。** 证据要是自己识别出来的现象。别人的一句话、一条新闻，不能直接改执行单。它先进抬头看路：写清什么变了、凭什么、碰到哪一阶段的对错标志，再定停、继续，还是回到哪一格。拿实际情况来对照，用 [`/flow-rsi`](../flow-rsi/SKILL.md)。
8. **风险先于收益。** 战略格先把曲线做成不太会输，战术格再旋旋钮：先定曲调，再开大音量。用收益导向排计划，容易赌大、赌过、赌迟。
9. **算账的格要直言不讳。** 战术格发现上游错了，直接写错在哪、风险有多大。不绕弯，也不为了顺着用户把错说软。
10. **用不着的格不硬凑。** 小活可能只要战术和执行两格；开放的点子才从发散开始。卡上写明跳了哪格、为什么跳。
11. **现实世界里的扳机归人。** 下单、付款、发布、对外发消息，agent 只写到执行单，由人来按。agent 不越格替人扣扳机。

## 三、两种用法

**生成：从点子到执行。** 从发散一格一格走到执行。抬头看路在战术和执行之间看一次，之后按卡上的对错标志和触发条件再看。

**体检：已有方案，五格各挑一遍。** 方案已经在了，五格依次挑刺：发散找黑天鹅，收敛找没说出口的假设，战略找停点、时间和押在同一件事上的风险，战术算账、做敏感性和横向比，执行问「给我一条能照着做的单」。挑出的东西写进卡的「体检」栏，并写明方案改不改。

## 四、两个领域

### 投资

- 战略格先定：这件事里谁在买单、认不认得出；用哪一种策略，不要几种一起上。
- 最多能输多少，写成仓位和止损。仓位跟波动反着走：低波大仓，高波小仓。
- 对错标志写成看得见、能核对的东西：哪根线、哪张表、哪天。
- 卡放在这次任务已有的工作记录旁边，同一个目录，文件名 `team-card-YYYY-MM-DD-<slug>.md`。工作记录里加一行链接过去，不另开目录。
- 执行格止于执行单，下单的是人。

### 写代码（flow_coding 及产品仓）

叠在八段上，不另起管道。

| 格 | 对上的段 |
|----|---------|
| 发散 | classify 之前，需求还开放的时候 |
| 收敛 | classify + define |
| 战略 | plan：合同句、边界、把 keep 测试当对错标志、在哪停 |
| 战术 | build |
| 执行 | verify → deliver，按 plan 走 |
| 抬头看路 | 自愈 3 × 3 触顶，或 review 发现计划外的事 → 回 plan，不在 build 里临场改合同 |

卡放在 `features/<id>/track/team-card.md`。

## 五、一轮怎么走

1. **开工。** 仓库启用了 [`/bayes-lessons`](../bayes-lessons/SKILL.md) 的，先 `recall`。
2. **认格。** 把任务拆成块，每块标一格，写进卡的「分工」栏。跳过的格写理由。
3. **按顺序跑格。** 每格只读卡上的上游栏，只写自己那一栏。
4. **战略栏是闸门。** 阶段、对错标志、停点、最多能输多少，四样缺一样就不进战术。
5. **抬头看路。** 执行前看一次；执行中碰到触发条件再看。
6. **收工。** 卡末写「这一轮」：跳了哪格、为什么，抬头看路看见了什么，谁扣的扳机。记忆按该库的 bayes-lessons 规矩落。

## 六、验收

可见即可续：

```
看得见的 team card → 跨过 新 session、清掉对话记忆 → 仍能只凭这张卡做抬头看路，说出该停、继续还是回哪一格
```

跑法：新开一个会话，只给它卡和一条新事件，不给对话历史。答不出来，说明卡没写够，要改的是卡，不是答案。

示例卡（虚构，只用来演示体检和验收）：[examples/daily-sync-team-card.md](examples/daily-sync-team-card.md)。战略栏的四样里，最多能坏多少和停点都没写，所以不进战术。

## 七、相邻技能

| 技能 | 关系 |
|------|------|
| [`/flow-rsi`](../flow-rsi/SKILL.md) | 抬头看路时拿实际情况来对照；一轮下来认识的更新落到三处 |
| [`/bayes-lessons`](../bayes-lessons/SKILL.md) | 记忆。检验点是还没发生的事，写在卡上，不进库 |
| [`/flow-coding-software-engineering`](../flow-coding-software-engineering/SKILL.md) | 八段管道。flow-team 只说每一段该戴哪顶帽子 |
