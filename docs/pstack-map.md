# pstack 去向清单

workflow 开工以后的工作方式以 pstack 为准。这份清单逐项记下 pstack 的内容落到了 workflow 哪里，供维护者核对有没有漏，以及上游更新后按差异补。

- **来源**：[cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack) 的 `pstack` 目录，版本 0.15.51，提交 `6ddd43568b1b`（2026-12-17），MIT 许可，Copyright (c) 2026 Lauren Tan。
- **吸收方式**：只取机制，用中文重写，不逐句翻译；不带 Cursor 专属功能、GitHub 专属命令和要另装运行环境的工具。
- **冲突时**：沟通主线、授权底线、先止血、防线建议、交付前核对按 workflow 原有写法；其余以 pstack 为准。
- **不自动跟上游**：上游更新后，对比 0.15.51 到新版本的差异，逐项补进本清单和对应分册。

状态：`6.10.0`、`6.11.0`、`6.12.0` 已并入该版本；`不收` 后面写原因。

## 6.14.0 改掉的 pstack 规则

换上 Opus 5.6 后按真实会话复查，owner 于 2026-12-31 选定。依据见 CHANGELOG 6.14.0。

| 原来照 pstack 的规则 | 现在 | 位置 |
|---|---|---|
| 按角色写模型和强度，写代码、做判断一律最高强度 | 强度按活分中、高两档，预计超过半小时的整块活可以更高；复核派固定助手，强度预先配好 | [执行](../references/plan.md)“派发与并行” |
| 默认新开子代理 | 同一件活的后几轮续用原来那个，新的活才新开 | [执行](../references/plan.md)“派发与并行” |
| 主会话只派发和验收，写代码派出去 | 默认主会话自己写，互不依赖的大块才派；没参与写的人来验这一条不变 | [执行](../references/plan.md)、[造](../references/playbooks-build.md)、[修与调](../references/playbooks-change.md) |
| 功能有多种合理写法时必须开竞技场，不能跳过 | 选错了很难回头时才开 | [造](../references/playbooks-build.md)“功能”、[协作](../references/team.md)“竞技场” |
| 自动驾驶两套、长任务记录三节、评审模式和验证技能示例各自全译 | 合并、压措辞、示例留骨架，主要规则经逐条核对补回 | [落地](../references/playbooks-ship.md)、[长跑与接手](../references/playbooks-run.md)、[验证技能](../references/verify-kit.md) |
| 把做法的步骤、并发检查点抄进任务清单 | 照步骤做，跳过哪步说明原因；任务清单只列用户关心的几步 | 入口“按任务类型的做法”、五份分册开头 |

## 第 1 批（6.10.0）改掉的现有规则

| 原规则 | 现在 | 位置 |
|---|---|---|
| 代码节奏：每片先写一条失败测试 | 便宜才先写；每片停在查得了的状态 | [执行](../references/plan.md)“派发与并行” |
| 执行者说完成，主会话自己跑一遍 | 另加：写的人不验自己的改动 | [验真](../references/prove.md)“谁来验” |
| 无 | 检查要先见过它报错 | [专项检查](../references/checks.md)“检查要先见过它报错” |
| 诊断：同类问题只列出，不顺手改 | 范围内的一并修，范围外的列出 | [诊断](../references/diagnose.md)“4 止血和修源头” |
| 同一问题再次出现：修自动检查 | 四级修法，停在管得住的最高一级 | [复盘](../references/learn.md)“同一问题再次出现” |

## 主入口 `poteto-mode/SKILL.md`

| pstack 的内容 | 去向 | 状态 |
|---|---|---|
| Non-negotiables：汇报里点名用到的原则和它改变的决定 | [原则](../references/principles.md)开头“点名” | 6.10.0 |
| Non-negotiables：首条消息复述目标和最小改动 | 入口“沟通”已有（三件事、我的理解），不重复 | 不收：workflow 原有写法覆盖 |
| Non-negotiables：跑一下就能定的岔路，做原型不去问 | [原则](../references/principles.md)“不卡在人身上”；原型做法见[造](../references/playbooks-build.md)“原型” | 6.10.0 / 6.11.0 |
| Non-negotiables：按任务类型指到各技能 | 入口“按需读取”的协作行和“按任务类型的做法”表；Cursor 专属技能（deslop、control-ui 等）不带，改写成“用宿主能操作它的工具” | 6.11.0 |
| Principles 索引 | [原则](../references/principles.md) | 6.10.0 |
| Autonomy：可回退的直接做，不可逆的先停 | 入口“授权底线”不变；只吸收“授权内不停、跑一下能定的不问” | 6.10.0 |
| Autonomy：可以说不，给真实判断 | 入口“主动纠偏” | 6.11.0 |
| Subagents：按角色定模型档位、默认新开子代理、自己对子代理的活负责 | [执行](../references/plan.md)“派发与并行”，写成相对档位，不写死型号；6.14.0 改过，见本文开头 | 6.11.0 |
| Writing the reply：短句、先说对用户变了什么、每个说法带证据或标签 | 证据标签在[验真](../references/prove.md)“证明走到第几级”；句子写法在[文档写作](../references/writing.md) | 6.10.0 / 6.12.0 |
| Playbooks 索引 | 入口“按任务类型的做法” | 6.11.0 |
| `worker.md` 子代理守则 | [协作](../references/team.md)“子代理守则”逐条收；验收标准和拦截门槛也在[验真](../references/prove.md)“谁来验” | 6.11.0 |
| `references/bugbot-triage.md` 评审机器人意见的分拣 | [落地](../references/playbooks-ship.md)“评审意见分拣”，10 种模式逐条收 | 6.11.0 |
| `scripts/`（watch-pr、worktree-audit、bootstrap） | — | 不收：GitHub 和 Cursor 专属脚本，方法随对应做法收 |

## 24 条原则（全部 6.10.0，位置都在[原则](../references/principles.md)）

| pstack 原名 | 中文叫法 |
|---|---|
| Laziness Protocol | 懒惰协议 |
| Foundational Thinking | 先打地基 |
| Redesign from First Principles | 按第一性原理重设计 |
| Attack the Premise | 攻击前提 |
| Subtract Before You Add | 先减后加 |
| Minimize Reader Load | 减轻读者负担 |
| Outcome-Oriented Execution | 以结果为准 |
| Experience First | 体验优先 |
| Exhaust the Design Space | 穷尽设计空间 |
| Build the Lever | 造杠杆 |
| Model the Domain | 给领域建模 |
| Boundary Discipline | 守住边界 |
| Type System Discipline | 类型纪律 |
| Make Operations Idempotent | 操作幂等 |
| Migrate Callers Then Delete Legacy APIs | 迁完调用方就删旧接口 |
| Separate Before Serializing Shared State | 先分离，再串行 |
| Prove It Works | 证明它能用 |
| Fix Root Causes | 修根因 |
| Sequence Work into Verifiable Units | 排成可验证的小步 |
| Test Behavior, Not Implementation | 测行为，不测实现 |
| Explain the Number | 解释这个数 |
| Guard the Context Window | 守住上下文窗口 |
| Never Block on the Human | 不卡在人身上 |
| Encode Lessons in Structure | 把教训写进结构 |

## 22 套做法 `poteto-mode/playbooks/`

全部在 6.11.0 并入，一套一节，按任务类型分成五份分册，入口“按任务类型的做法”一表指路。

| pstack 原名 | 中文叫法与位置 | 状态 |
|---|---|---|
| Investigation | 调查：[查清楚](../references/playbooks-find.md)“调查” | 6.11.0 |
| Bug fix | 修 bug：[修与调](../references/playbooks-change.md)“修 bug” | 6.11.0 |
| Perf issue | 性能问题：[修与调](../references/playbooks-change.md)“性能问题” | 6.11.0 |
| Hillclimb | 爬坡：[修与调](../references/playbooks-change.md)“爬坡” | 6.11.0 |
| Runtime forensics | 运行时取证：[查清楚](../references/playbooks-find.md)“运行时取证” | 6.11.0 |
| Trace forensics | 追踪取证：[查清楚](../references/playbooks-find.md)“追踪取证” | 6.11.0 |
| Feature | 功能：[造](../references/playbooks-build.md)“功能” | 6.11.0 |
| Refactoring | 重构：[修与调](../references/playbooks-change.md)“重构” | 6.11.0 |
| Prototype | 原型：[造](../references/playbooks-build.md)“原型” | 6.11.0 |
| Visual parity | 视觉一致：[造](../references/playbooks-build.md)“视觉一致” | 6.11.0 |
| Authoring a skill | 写技能：[造](../references/playbooks-build.md)“写技能” | 6.11.0 |
| Eval | 评测：[造](../references/playbooks-build.md)“评测” | 6.11.0 |
| Babysit | 看护：[落地](../references/playbooks-ship.md)“看护” | 6.11.0 |
| Shipping | 落地：[落地](../references/playbooks-ship.md)“落地” | 6.11.0 |
| Autonomous run | 自主运行：[长跑与接手](../references/playbooks-run.md)“自主运行” | 6.11.0 |
| Autopilot-full | 全程自动驾驶：[落地](../references/playbooks-ship.md)“自动驾驶” | 6.11.0；合并与否按 workflow 授权底线 |
| Autopilot-stack | 自动驾驶到待合并：[落地](../references/playbooks-ship.md)“自动驾驶”末段 | 6.11.0 |
| Session pickup | 会话接手：[长跑与接手](../references/playbooks-run.md)“接手某一个旧会话” | 6.11.0 |
| Pause safely | 安全暂停：[长跑与接手](../references/playbooks-run.md)“暂停” | 6.11.0 |
| Multi-phase plan | 多阶段计划：[长跑与接手](../references/playbooks-run.md)“多阶段计划” | 6.11.0 |
| Worktree cleanup | 清理工作树：[长跑与接手](../references/playbooks-run.md)“清理工作树” | 6.11.0；`worktree-audit.sh` 不带，清点方法逐条收 |
| Opening a PR | 开合并请求：[落地](../references/playbooks-ship.md)“开合并请求” | 6.11.0 |

## 技能 `skills/`

| pstack 技能 | 讲什么 | 去向 | 状态 |
|---|---|---|---|
| benchmark-checklist | 量出的数先过七问 | [专项检查](../references/checks.md)“量出的数” | 6.10.0 |
| blast-radius | 改动会碰坏别处的什么 | [验真](../references/prove.md)“证明走到第几级”和[专项检查](../references/checks.md)“爆炸半径” | 6.10.0 / 6.11.0 |
| correct | 把重复犯的错做成检查 | [复盘](../references/learn.md)“同一问题再次出现” | 6.10.0 |
| tdd | 便宜才先写失败测试 | [执行](../references/plan.md)“派发与并行” | 6.10.0 |
| architect | 写代码前先画两种形状 | [协作](../references/team.md)“画架构” | 6.11.0 |
| arena | 同题多做，选底稿再嫁接 | [协作](../references/team.md)“竞技场” | 6.11.0 |
| swarm | 分片并发，汇成一份报告 | [协作](../references/team.md)“蜂群” | 6.11.0 |
| interrogate | 多个对手找错，只留跑得出来的 | [协作](../references/team.md)“拷问” | 6.11.0 |
| no-comments | 删注释，把约束做成检查 | [协作](../references/team.md)“不留注释”；项目另有约定的从项目 | 6.11.0 |
| figure-it-out | 没有现成做法时自己设计一套 | [长跑与接手](../references/playbooks-run.md)“自己想办法” | 6.11.0 |
| show-me-your-work | 长任务的决策记录 | [长跑与接手](../references/playbooks-run.md)“决策记录”；`log.sh` 不带，清洗规则（去制表符和换行、公式字符加引号）写进正文 | 6.12.0 |
| recall | 开工前找回最近的工作上下文 | [长跑与接手](../references/playbooks-run.md)“找回最近的背景” | 6.12.0 |
| ketchup | 把用户离开后的变化讲给他 | [长跑与接手](../references/playbooks-run.md)“补进展”；几个选项之间的决定按入口五格 | 6.12.0 |
| how / why / teach | 讲清怎么运作、为什么这样、让人真懂 | [讲解](../references/explain.md) | 6.12.0 |
| create-verification-skill / maintain-verification-skill | 给项目生成并维护功能验证清单 | [验证技能](../references/verify-kit.md)；示例的“搜索”一份 6.14.0 起留骨架，“新建笔记”一份只留它独有的要点 | 6.12.0 |
| create-formal-verification-skill / maintain-formal-verification-skill | 给项目生成并维护形式化验证 | [验证技能](../references/verify-kit.md)；`/statechart` 改成“把反例讲成步骤、通过时画状态图”，工具由宿主和项目定 | 6.12.0 |
| technical-writing / unslop | 技术文档写法、去 AI 腔 | [文档写作](../references/writing.md)；英文专属的规则（冠词、-ing、连字符）换成中文对应的，编号保留；界面文案仍按 web-mandarin | 6.12.0 |
| reflect | 从会话里提炼长期教训 | [复盘](../references/learn.md)“存什么”和“从会话里提炼教训”；“改插件缓存前先复制”改成“改源码仓库，不改安装副本” | 6.10.0 / 6.12.0 |
| no-prose | 给代理看的文字能做成检查的都做成检查 | [复盘](../references/learn.md)“清理给代理看的文字”；消融评测说清用量、等用户批准再跑，本技能自己按贡献指南不跑 | 6.12.0 |
| automate-me | 把用户的工作习惯写成技能 | [复盘](../references/learn.md)“把工作习惯写成技能”；日常偏好仍记进记忆 | 6.12.0 |
| sharpen / reframe / in-your-own-words / bro | 把任务做深、换成行家的词、复述目标、说人话 | [由宽到窄](../references/frame.md)“复述目标”“把任务做深”“换成行家的词”；[汇报](../references/report.md)“说人话” | 6.12.0 |
| typescript-best-practices | TypeScript 写法 | [TypeScript](../references/typescript.md)：16 条规则和每条的示例 | 6.12.0 |
| statechart | 用 TLA+ 或 Lean 画状态图 | — | 不收：要另装 Java 等运行环境；“把反例讲成代码里的几步”随形式化验证收 |
| setup-pstack | 配各角色用哪个模型 | — | 不收：写死 Cursor 的模型配置；档位思路已在 6.11.0 写成相对档位 |
| make-bot-ui / ketchup-video | Cursor 自动化界面、汇报视频 | — | 不收：Cursor 专属功能 |
| poteto-help | pstack 自己的使用帮助 | “怎么写提示”进 README“怎么给代理下任务”；其余是 pstack 自己的安装和索引 | 6.12.0 / 不收 |

## 其他

| pstack 的内容 | 去向 | 状态 |
|---|---|---|
| `agents/poteto-agent.md` | “子代理开工先读守则”收进[协作](../references/team.md)“子代理守则” | 6.11.0；Cursor 子代理定义本身不收 |
| `agents/comment-sicko.md` | [协作](../references/team.md)“删注释评审的规矩” | 6.11.0 |
| `automations/benny/` | — | 不收：Cursor 自动化和聊天工具专属；复现并修复的方法随“修 bug”收 |
| `docs/guide/`、`README.md` | “验法跟着改动走”已进[验真](../references/prove.md)“说完成前”；其余是给人看的教程 | 6.10.0 / 不收 |
| `docs/harness/claude-code.md` | — | 不收：宿主适配说明 |
