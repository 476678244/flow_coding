# Index · skills

Flow Coding 技能目录。先读 [Soul.md](Soul.md) 与 [Agents.md](Agents.md)，范式正文见根 [README_zh.md](../README_zh.md)。

## 先读

1. [Soul.md](Soul.md) — 这是什么、为什么做、什么算成功
2. [Agents.md](Agents.md) — 怎么选技能、怎么嵌套、什么禁止
3. 本文件 — 地图与现状

原则如果和实现细节冲突，听 Soul。约定如果和临时代码冲突，改代码，不改原则。

## 现在有什么

分层如下。不要把学习层、环境层、内容层画进交付八段。

```
学习层    self-reflect-after-bug-fix
认知层    bayes-lessons-setup → bayes-lessons（不在交付八段上）
          flow-rsi（交换·比较·反复：拿现实、实践和原件迭代认识，再落到新稿、旧库、规则和记忆）
          flow-team（以 MBTI 为基石的分工：三问定格——NFP 发散·NTP 收敛·NFJ 战略·NTJ 战术·STJ 执行＋NTP 抬头看路，交接靠卡）
                ↑ deliver 关账后上来（默认）
交付层    classify → define → plan → build → verify → review → QA_Check → deliver
            │         │         └────────── new_feature_pick_and_implement ──────────┘
            └─ new_feature_req ─┘
            type=bug → new_bug_fix（已有夹 track/bug-…/，八段都走）
            type=ui 且只要设计 → ui-design-roundtable（build 前停）

验证层    flow_coding_testing  +  flow_coding_logging  +  flow_coding_chrome_cdp

环境层    markdown-preview-obsidian（编辑器环境配置，不在交付管道上）

内容层    flow-vedio（代码出讲解视频，不在交付管道上）
```

图例：✅ 已提供入口，不代表行为已通过验收。每次改技能跑[跨技能回归](../tests/test_skill_contracts.py)；没有实际执行、仅有说明或跳过的用例都不算验证。

### 怎么知道还能用

在仓库根、已装 pytest 和 Playwright 的 Python 环境中运行 `python -m playwright install chromium`，再跑 `python -m pytest tests features -q -rs`。Linux 无显示器时加 `xvfb-run -a`。缺浏览器依赖时本地测试可跳过，不能据此宣称浏览器验收通过。

| 检查 | 能证明什么 |
| --- | --- |
| 入口 | 技能名与目录、目录表、路由表和本地链接一致；不证明模型能正确选技能 |
| [建夹与接续](flow-coding-software-engineering/scripts/feature.py) | 看得见的合同夹 → 跨过进程退出 → 仍能定位下一段并写回；缺段、跳段、阻塞、占位有反例 |
| 验证 | 看得见的草稿 → 跨过刷新 → 仍能编辑；失败和未知动作不得报成功 |
| 引文 | 顺序颠倒的片段不算原话；只查字面，不裁决含义 |

下一批按[评测集研究与公开样本](../evals/README.md)先测 `flow-team` 的停与续，再测只给新会话记录页、不给历史时能否找到卡、打开交付页、追加一轮并保留上一轮。路径能打开和判断正确分开验。

### 三件套

| 文件 | 作用 |
| --- | --- |
| [Soul.md](Soul.md) | 本目录为何存在 |
| [Agents.md](Agents.md) | 选技能、嵌套、once/keep、交人 |
| [Index.md](Index.md) | 本图 |

### 交付层

| 夹 | 作用 | 状态 |
| --- | --- | --- |
| [flow-coding-software-engineering/](flow-coding-software-engineering/SKILL.md) | 总管八段；一次一件。模板在 [templates/](flow-coding-software-engineering/templates/Index.md) | ✅ |
| [new_feature_req/](new_feature_req/SKILL.md) | classify + define；从模板建合同夹。不改产品 | ✅ |
| [new_feature_pick_and_implement/](new_feature_pick_and_implement/SKILL.md) | plan（若薄）+ build → deliver | ✅ |
| [new_bug_fix/](new_bug_fix/SKILL.md) | `type=bug` 八段；先红 keep 再修。不开新主题夹 | ✅ |

once / keep：[templates/tests.md](flow-coding-software-engineering/templates/tests.md)。

### 学习层

| 夹 | 作用 | 状态 |
| --- | --- | --- |
| [self-reflect-after-bug-fix/](self-reflect-after-bug-fix/SKILL.md) | 洞关账后：测试 / 系统 / log / 架构为何没预防；可嵌套 req | ✅ |

正文落在出洞夹 `track/bug-…/reflection.md` 与 `self-reflect.md`。

### 认知层

不在交付八段上。点名之后，在**被打开的那个仓库**里记事实。

| 夹 | 作用 | 状态 |
| --- | --- | --- |
| [bayes-lessons-setup/](bayes-lessons-setup/SKILL.md) | 启用 Nicole × 本仓的一份库：`scripts/setup.py` 打开 `.bayes_lessons/`、生成元数据框架 `template.md`；填框架、定柜子、第一次 investigate 捕捉事件数据 | ✅ |
| [flow-rsi/](flow-rsi/SKILL.md) | Recursive Self-Improvement：交换·比较·反复是迭代认识的原理，不是清单，也不只是案头核对。拿新材料碰记录、认识、实践和自己的规则记忆，错在哪改哪；一轮先看认识变了没有，再看三处都变了；记忆按 bayes-lessons 落，知 · 行 · 信一圈。`scripts/verify_quotes.py` 只查稿 → 原件的引号 | ✅ |
| [flow-team/](flow-team/SKILL.md) | 以 MBTI 为出发点和基石：agent 拆活、派活时先认格。MBTI 三问（没做/在做 N·S，看远/看近 F·T，放开/收口 P·J）拼出五格（NFP 发散 · NTP 收敛 · NFJ 战略 · NTJ 战术 · STJ 执行）加一个抬头看路检查点；六十分就够，一格一个 pass，不急着算，风险先于收益；交接靠 [team-card](flow-team/templates/team-card.md)，卡是任务账本，轮次追加不覆盖，新会话只凭卡就能接着做。创作 HTML 时工作室是临时过程面，收工拆成交付页和记录页，记录页回链卡。叠在八段上，不另起管道；现实世界里的扳机归人 | ✅ |
| [bayes-lessons/](bayes-lessons/SKILL.md) | agent 的贝叶斯大脑：按柜子 `recall --tag` 整柜重算；`note` 用原文片段作出处；`link` 存认知不当先验；一个人 + 一个仓库一份库，元数据框架 `template.md`；对事件、差异、异常敏感，不回避矛盾、漏洞、冲突；知 · 行 · 信和 flow-rsi 共用一圈 | ✅ |

### 设计（交付前停）

| 夹 | 作用 | 状态 |
| --- | --- | --- |
| [ui-design-roundtable/](ui-design-roundtable/SKILL.md) | 真实 DOM 底板 + 功能合同 + 定版 demo。不代替 build | ✅ |

请人先读 [assets/masters.md](ui-design-roundtable/assets/masters.md)。骨架存档 [references/](ui-design-roundtable/references/)。

### 验证层

| 夹 | 作用 | 状态 |
| --- | --- | --- |
| [flow_coding_testing/](flow_coding_testing/SKILL.md) | 5 阶段算法；Playwright 截图与比对 | ✅ |
| [flow_coding_logging/](flow_coding_logging/SKILL.md) | 三路落盘与三角定位 | ✅ |
| [flow_coding_chrome_cdp/](flow_coding_chrome_cdp/SKILL.md) | 真实 Chrome CDP；默认 sync profile | ✅ |

可见面约定：Playwright TS、viewport **1920×1080**。CDP：默认 rsync 日常 profile → `Chrome-CDP`，禁止把 `--no-sync` 写成默认。

### 环境层

不在交付八段上；配置的是编辑器环境本身。

| 夹 | 作用 | 状态 |
| --- | --- | --- |
| [markdown-preview-obsidian/](markdown-preview-obsidian/SKILL.md) | Devin / Cursor / Windsurf / VS Code 同一套 Obsidian 风格 md 预览：默认预览、双击跳源码、[[wikilink]]、共享主题 CSS | ✅ |

### 内容层

不在交付八段上；产出的是视频成片，不是产品代码。

| 夹 | 作用 | 状态 |
| --- | --- | --- |
| [flow-vedio/](flow-vedio/SKILL.md) | 脚本 + 导演卡 → TTS 时间轴 → Canvas `render(t)`（早一帧切、错峰进场）→ 无头 Chrome 逐帧 → 静帧按卡评审 + 冻帧检测 → ffmpeg 成片。样例 [examples/corner_defense/](flow-vedio/examples/corner_defense/) | ✅ |

## 尚未做

- 根上的 [Soul.md](../Soul.md)、[Agents.md](../Agents.md)、[Index.md](../Index.md) 已启用 `/bayes-lessons`。交付管道仍以本目录为准
- 不要擅自加「智能选技能」或第十条管道

新技能：新夹 + `SKILL.md` + 本表占行。路由变了改 [Agents.md](Agents.md)。身份变了改 [Soul.md](Soul.md)。
