---
repo: qybaihe__mu
lens: coverage
---
## Items

### finding: In mu/kyrn, a replay of real sessions found 15 test logs from two days of one developer's work and produced 0 candidates for the shadow-mode judge. Its promotion waits on real-session data that the authors say may take a long time
file: `kyrn/docs/09-test-log-admission.en.md`
> **Why there are 0 judge candidates.** These runs all used the default reporter on specific files: a passing file gets one line, and only failing files are expanded. The passing records and passing-test stdout I targeted with the synthetic samples barely exist here. The sample is only 15 logs from two days of one person's development, so it can't be extrapolated to other projects. It is enough to show that the synthetic benchmark and real usage have different distributions.
file: `kyrn/docs/09-test-log-admission.en.md`
> 5. Keep `jev` in shadow and evaluate it once the ledger has collected real judge candidates. With current usage, that may take a long time.
limits: 15 Vitest logs from one person over two days. The judge was never called in the replay. Neither shadow accuracy nor a promotion was measured.
decision: improving-the-harness/6 (condition): Promoting on real-session numbers stalls when real traffic rarely reaches the decision point. In this case the synthetic and real distributions differed.

### instance: In one mu hive run, steering peer messages straight into sub-agents re-woke ones that had finished: one report became a single 'Acknowledged…' line and another agent ran 3 extra rounds; delivery moved to an inbox released only at turn ends with tool calls (unmeasured)
file: `kyrn/docs/04-injection-points.md`
> | `browser-code` 的报告变成了一句 "Acknowledged. The decisive path is fully established…"；`pi-delta` 在 **Found** 之后又多跑了 3 轮"补充：…" | 投递用 steer 即时注入；agent 循环在**最后一轮之后**也会取 steer 队列，于是收工的蜂被晚到的消息重新唤醒，多跑几轮，而返回给主模型的是"最后一条消息" |
file: `kyrn/docs/04-injection-points.md`
> 收件箱：判断模型放行的消息先进 inbox，只在**还会继续的那一步**（有工具调用的 `turn_end`）交给蜂，不产生额外轮次
decision: harness-engineering/9 (condition): Steering into an agent on its final turn re-wakes it and overwrites its result; steer only at a step that will continue, otherwise hold the message.

### finding: In one mu hive run, the call returned at 551 s although two sub-agents finished at 266 s and 397 s, because it waited for the slowest with no time budget; mu added a per-agent budget (default 10 minutes) that first asks for the report
file: `kyrn/docs/04-injection-points.md`
> | `pi-delta` 266 s 收工、`judge-code` 397 s 收工，整个 hive 到 551 s 才返回（`jev-web` 在被反爬拦住的搜索页上反复试） | 只等最慢的一只；没有时间预算 | 每只蜂 `beeMinutes`（默认 10）到点先**请它交报告**；
limits: One user-reported run reconstructed from logs; the slow agent was retrying a blocked search page; no before/after timing for the fix.
decision: harness-engineering/10 (condition): Parallel dispatch makes the delay the slowest call, so one stuck call sets the whole latency; a per-call deadline that asks for a partial answer bounds it.

### finding: mu sub-agents took 5–7 s from start to first model call and lingered 3.3 s after finishing; skipping the child preflight and exiting 1.5 s after the settled signal brought 3 delegate sub-agents back in 15 s in one measured run
file: `kyrn/docs/04-injection-points.md`
> | 每只蜂启动到第一次模型调用 5–7 s，结束后进程还要拖 3.3 s | 子进程也跑 preflight（还会覆盖父进程路由好的思考强度）；结束后 undici keep-alive 连接把进程挂住 | 子进程跳过 preflight；以 `agent_settled` 为完成信号，1.5 s 后主动结束进程。实测 3 只 delegate 子代理：全部返回用时 15 s |
limits: Single measured run after the fix; no matched before-run of the same delegate task; tasks not described.
decision: harness-engineering/10 (supports): Counting every wait from arrival exposes non-model overhead (preflight, process exit) that can rival model latency.
