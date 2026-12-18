# pstack 去向清单

workflow 开工以后的工作方式以 pstack 为准。这份清单逐项记下 pstack 的内容落到了 workflow 哪里，供维护者核对有没有漏，以及上游更新后按差异补。

- **来源**：[cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack) 的 `pstack` 目录，版本 0.15.51，提交 `6ddd43568b1b`（2026-12-17），MIT 许可，Copyright (c) 2026 Lauren Tan。
- **吸收方式**：只取机制，用中文重写，不逐句翻译；不带 Cursor 专属功能、GitHub 专属命令和要另装运行环境的工具。
- **冲突时**：沟通主线、授权底线、先止血、防线建议、交付前核对按 workflow 原有写法；其余以 pstack 为准。
- **不自动跟上游**：上游更新后，对比 0.15.51 到新版本的差异，逐项补进本清单和对应分册。

状态：`6.10.0` 已并入该版本；`第 2 批`、`第 3 批` 已排期未做；`不收` 后面写原因。

## 第 1 批（6.10.0）改掉的现有规则

| 原规则 | 现在 | 位置 |
|---|---|---|
| 代码节奏：每片先写一条失败测试 | 便宜才先写；每片停在查得了的状态 | [执行](../references/plan.md)“派发与并行” |
| 执行者说完成，主会话自己跑一遍 | 另加：写的人不验自己的改动 | [验真](../references/prove.md)“谁来验” |
| 无 | 检查要先见过它报错 | [验真](../references/prove.md)“检查要先见过它报错” |
| 诊断：同类问题只列出，不顺手改 | 范围内的一并修，范围外的列出 | [诊断](../references/diagnose.md)“4 止血和修源头” |
| 同一问题再次出现：修自动检查 | 四级修法，停在管得住的最高一级 | [复盘](../references/learn.md)“同一问题再次出现” |

## 主入口 `poteto-mode/SKILL.md`

| pstack 的内容 | 去向 | 状态 |
|---|---|---|
| Non-negotiables：汇报里点名用到的原则和它改变的决定 | [原则](../references/principles.md)开头“点名” | 6.10.0 |
| Non-negotiables：首条消息复述目标和最小改动 | 入口“沟通”已有（三件事、我的理解），不重复 | 不收：workflow 原有写法覆盖 |
| Non-negotiables：跑一下就能定的岔路，做原型不去问 | [原则](../references/principles.md)“可回退的事不等人”；原型做法见第 2 批 | 6.10.0 |
| Non-negotiables：按任务类型指到各技能 | 入口按任务类型指路 | 第 2 批 |
| Principles 索引 | [原则](../references/principles.md) | 6.10.0 |
| Autonomy：可回退的直接做，不可逆的先停 | 入口“授权底线”不变；只吸收“授权内不停、跑一下能定的不问” | 6.10.0 |
| Autonomy：可以说不，给真实判断 | 执行分册 | 第 2 批 |
| Subagents：按角色定模型档位、默认新开子代理、自己对子代理的活负责 | 执行分册，写成相对档位，不写死型号 | 第 2 批 |
| Writing the reply：短句、先说对用户变了什么、每个说法带证据或标签 | 证据标签已进[验真](../references/prove.md)“证明走到第几级”；其余进汇报分册 | 6.10.0 / 第 3 批 |
| Playbooks 索引 | 入口按任务类型指路 | 第 2 批 |
| `worker.md` 子代理守则 | 验收标准不加码、拦要有证据已进[验真](../references/prove.md)“谁来验”；其余进执行分册 | 6.10.0 / 第 2 批 |
| `references/bugbot-triage.md` 评审机器人意见的分拣 | 随“盯合并请求”做法 | 第 2 批 |
| `scripts/`（watch-pr、worktree-audit、bootstrap） | — | 不收：GitHub 和 Cursor 专属脚本，方法随对应做法收 |

## 24 条原则（全部 6.10.0，位置都在[原则](../references/principles.md)）

| pstack 原名 | 中文叫法 |
|---|---|
| Laziness Protocol | 最小改动 |
| Foundational Thinking | 先定数据形状 |
| Redesign from First Principles | 按从头设计来改 |
| Attack the Premise | 先验前提 |
| Subtract Before You Add | 先减后加 |
| Minimize Reader Load | 减轻读者负担 |
| Outcome-Oriented Execution | 直奔终态 |
| Experience First | 体验优先 |
| Exhaust the Design Space | 多做几版再定 |
| Build the Lever | 先造工具 |
| Model the Domain | 把领域写进结构 |
| Boundary Discipline | 校验放在边界 |
| Type System Discipline | 让类型挡住错 |
| Make Operations Idempotent | 操作可重跑 |
| Migrate Callers Then Delete Legacy APIs | 迁完就删旧接口 |
| Separate Before Serializing Shared State | 先分开，再排队 |
| Prove It Works | 在真东西上验 |
| Fix Root Causes | 修根因 |
| Sequence Work into Verifiable Units | 一步一验 |
| Test Behavior, Not Implementation | 测行为，不测实现 |
| Explain the Number | 讲清这个数 |
| Guard the Context Window | 护住上下文 |
| Never Block on the Human | 可回退的事不等人 |
| Encode Lessons in Structure | 教训写进结构 |

## 22 套做法 `poteto-mode/playbooks/`

全部排在第 2 批，落成一组按任务类型的做法分册，入口加一张指路表。已提前并入的部分单独标出。

| pstack 原名 | 中文叫法 | 状态 |
|---|---|---|
| Investigation | 调查 | 第 2 批 |
| Bug fix | 修 bug | 第 2 批；“便宜才先写失败测试”已进 6.10.0 |
| Perf issue | 提速 | 第 2 批；数字怎么验已进 6.10.0 |
| Hillclimb | 持续调优 | 第 2 批 |
| Runtime forensics | 运行时取证 | 第 2 批 |
| Trace forensics | 追踪文件取证 | 第 2 批 |
| Feature | 做功能 | 第 2 批 |
| Refactoring | 重构 | 第 2 批 |
| Prototype | 原型 | 第 2 批 |
| Visual parity | 像素级对齐 | 第 2 批 |
| Authoring a skill | 写技能 | 第 2 批 |
| Eval | 评测 | 第 2 批 |
| Babysit | 盯合并请求 | 第 2 批 |
| Shipping | 落地一串合并请求 | 第 2 批；“写的人不验”“结论只管验过的那一版”已进 6.10.0 |
| Autonomous run | 无人值守运行 | 第 2 批 |
| Autopilot-full | 全自动到合并 | 第 2 批；按 workflow 授权底线，不自行合并 |
| Autopilot-stack | 全自动到待合并 | 第 2 批 |
| Session pickup | 接手上一个会话 | 第 2 批 |
| Pause safely | 安全暂停 | 第 2 批 |
| Multi-phase plan | 多阶段计划 | 第 2 批 |
| Worktree cleanup | 清理工作树 | 第 2 批 |
| Opening a PR | 开合并请求 | 第 2 批 |

## 技能 `skills/`

| pstack 技能 | 讲什么 | 去向 | 状态 |
|---|---|---|---|
| benchmark-checklist | 量出的数先过七问 | [验真](../references/prove.md)“量出的数” | 6.10.0 |
| blast-radius | 改动会碰坏别处的什么 | 证明分五级已进[验真](../references/prove.md)“证明走到第几级”；步骤进做法分册 | 6.10.0 / 第 2 批 |
| correct | 把重复犯的错做成检查 | [复盘](../references/learn.md)“同一问题再次出现” | 6.10.0 |
| tdd | 便宜才先写失败测试 | [执行](../references/plan.md)“派发与并行” | 6.10.0 |
| architect | 写代码前先画两种形状 | 执行分册 | 第 2 批 |
| arena | 同题多做，选底稿再嫁接 | 执行分册 | 第 2 批 |
| swarm | 分片并发，汇成一份报告 | 执行分册 | 第 2 批 |
| interrogate | 多个对手找错，只留跑得出来的 | 执行分册 | 第 2 批 |
| no-comments | 删注释，把约束做成检查 | 执行分册；项目另有约定的从项目 | 第 2 批 |
| figure-it-out | 没有现成做法时自己设计一套 | 做法分册 | 第 2 批 |
| show-me-your-work | 长任务的决策记录 | 长任务分册 | 第 3 批 |
| recall | 开工前找回最近的工作上下文 | 长任务分册 | 第 3 批 |
| ketchup | 把用户离开后的变化讲给他 | 长任务分册；形态按 workflow 汇报 | 第 3 批 |
| how / why / teach | 讲清怎么运作、为什么这样、让人真懂 | 调查与讲解分册 | 第 3 批 |
| create-verification-skill / maintain-verification-skill | 给项目生成并维护功能验证清单 | 验证清单分册 | 第 3 批 |
| create-formal-verification-skill / maintain-formal-verification-skill | 给项目生成并维护形式化验证 | 验证清单分册；只收方法，不带工具 | 第 3 批 |
| technical-writing / unslop | 技术文档写法、去 AI 腔 | 文档写作分册；中文用语仍以 web-mandarin 为准 | 第 3 批 |
| reflect | 从会话里提炼长期教训 | “半年后还成立才留”已进[复盘](../references/learn.md)“存什么”；其余进复盘 | 6.10.0 / 第 3 批 |
| no-prose | 给代理看的文字能做成检查的都做成检查 | 复盘分册 | 第 3 批 |
| automate-me | 把用户的工作习惯写成技能 | 复盘分册；改技能仍要用户批准 | 第 3 批 |
| sharpen / reframe / in-your-own-words / bro | 把任务做深、换成行家的词、复述目标、说人话 | 沟通分册，不和三件事冲突的收 | 第 3 批 |
| typescript-best-practices | TypeScript 写法 | 第 3 批时细读再定收不收 | 第 3 批 |
| statechart | 用 TLA+ 或 Lean 画状态图 | — | 不收：要另装 Java 等运行环境；“把反例讲成代码里的几步”随形式化验证收 |
| setup-pstack | 配各角色用哪个模型 | — | 不收：写死 Cursor 的模型配置；档位思路第 2 批写成相对档位 |
| make-bot-ui / ketchup-video | Cursor 自动化界面、汇报视频 | — | 不收：Cursor 专属功能 |
| poteto-help | pstack 自己的使用帮助 | — | 不收：workflow 的 README 承担；其中“怎么写提示”第 3 批时看有无独有方法 |

## 其他

| pstack 的内容 | 去向 | 状态 |
|---|---|---|
| `agents/poteto-agent.md` | — | 不收：Cursor 子代理定义；“子代理开工先读守则”的机制第 2 批收 |
| `agents/comment-sicko.md` | 随 no-comments | 第 2 批 |
| `automations/benny/` | — | 不收：Cursor 自动化和聊天工具专属；复现并修复的方法随“修 bug”收 |
| `docs/guide/`、`README.md` | “验法跟着改动走”已进[验真](../references/prove.md)“说完成前”；其余是给人看的教程 | 6.10.0 / 不收 |
| `docs/harness/claude-code.md` | — | 不收：宿主适配说明 |
