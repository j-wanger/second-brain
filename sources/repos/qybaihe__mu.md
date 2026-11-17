---
repo: qybaihe__mu
url: https://github.com/qybaihe/mu
commit: b71cd1821a120ab2abc2318bf0598ce5df079ee8
studied: 2026-11-16
files_read: [README.md, docs/benchmarks/terminal-bench-2.1.md, kyrn/docs/08-jev-retrospective.md, kyrn/docs/07-cache-investigation.md, packages/kyrn-judge/src/policy.ts, packages/kyrn-judge/src/decision.ts, packages/kyrn-judge/src/decisions/context-forget.ts, packages/kyrn-judge/src/decisions/tool-injection.ts, packages/kyrn-judge/src/extension/features/forgetting.ts, packages/kyrn-judge/src/extension/features/admission.ts, packages/kyrn-judge/src/extension/features/memory.ts, packages/kyrn-judge/src/extension/features/injection.ts]
---
A coding agent built as an extension on the pi harness that hands about 40 bounded yes/no, choice and score decisions in the agent loop (context admission, forgetting, command approval, injection screening, completion checks, memory) to a small judge model, logging every verdict to a ledger.

## Items

### 1. finding: On Terminal-Bench 2.1 (88 tasks x 3 attempts, same model), the small-judge harness passed 180 of 264 (68.2%) vs pi's 155 of 264 (58.7%), +9.5 points (95% interval +3.8 to +15.2), at $0.067 vs $0.069 per passed attempt.
file: `docs/benchmarks/terminal-bench-2.1.md`
> | Terminal-Bench 2.1, 88 tasks × 3 attempts | mu · Jev | mu · pre-release mude | pi |
> | --- | --- | --- | --- |
> | Attempts passed | 180 of 264 (68.2%) | 174 of 264 (65.9%) | 155 of 264 (58.7%) |
> | Difference from pi, 95% interval | +9.5 points (+3.8 to +15.2) | +7.2 points (+1.5 to +13.3) | |
file: `docs/benchmarks/terminal-bench-2.1.md`
> | Cost per passed attempt | $0.067 | $0.063 | $0.069 |
file: `docs/benchmarks/terminal-bench-2.1.md`
> - **Model.** MiMo v2.6 Pro (`xiaomi/mimo-v2.6-pro`) with reasoning effort high, for every configuration.
limits: 3 attempts per task, 88 of 89 tasks (one left out for an adapter bug); one model (MiMo v2.6 Pro); mu 0.1.12 on pi 1.3.0 vs control pi 1.4.0; one 16 GB Apple-silicon Mac under Rosetta, where 4 tasks fail for every configuration and absolute rates are about 4.5 points lower and not comparable to the leaderboard; reruns only for infrastructure failures by rules set beforehand; 95% interval from 10,000 bootstrap resamples, seed 0; later mu releases, mude 1.0, other models and benchmarks not measured.

### 2. finding: Losslessly folding exact repeats in failing test logs (no model call) cut 40.1% of characters in Jest logs, 26.7% in pytest, 9.2% in open-source Vitest, and 19.5% across all 71 logs (2,453,384 characters).
file: `README.md`
> | Jest, 4 open-source projects | 14 | 584,229 | 40.1% |
> | pytest, 2 open-source projects | 5 | 255,721 | 26.7% |
> | Vitest, 6 open-source projects | 18 | 530,853 | 9.2% |
> | Vitest, mu's own CI | 27 | 942,761 | 6.0% |
> | Vitest, the authors' sessions (2026-09-21) | 7 | 139,820 | 51.0% |
> | All | 71 | 2,453,384 | 19.5% |
file: `README.md`
> **Exact repeats.** A failing run often prints the same diff, DOM dump or stack trace once per failed test. mu keeps the first copy and replaces each later copy with a single line naming the lines it repeats. No model is called. The markers expand back to the original byte for byte, and the full log stays on disk, behind a pointer at the end of the output. How much goes depends on the runner: Jest and pytest print each failure's diff and stack trace in full, while Vitest's default reporter repeats less.
limits: mostly CI logs, the 6 most recent failed runs from each of 12 open-source projects chosen by test runner before measuring, cut to the last 2,000 lines or 50 KB; 7 author-session logs are an earlier sample; measures what reaches the model, not task completion; Go and Cargo output not recognized.

### 3. finding: Goal-aware test-log selection by a small judge (drop a block only at P(not needed) >= 0.9) cut 40.2% losing 0 of 72 required lines on 29 tuned goals and 46.4% losing 0 of 19 on 9 held-out goals; a goal-blind keep-failures-only filter cut more but lost 9 of 72 and 6 of 19.
file: `README.md`
> | Goal-aware selection | Tuned goals (29): cut | Required lines lost | Held-out goals (9): cut | Required lines lost |
> | --- | --- | --- | --- | --- |
> | mu · Jev | 40.2% | 0 of 72 | 46.4% | 0 of 19 |
> | Perfect judge | 52.5% | 0 of 72 | 46.5% | 0 of 19 |
> | Keep failures only | 61.9% | 9 of 72 | 59.4% | 6 of 19 |
file: `README.md`
> **Goal-aware selection.** With a verbose reporter, what's worth keeping depends on what you asked for. Passing tests are noise when you're debugging a failure, and evidence when you ask which tests ran. In a single request, the judge is asked about each block of passing tests and each block of test output: does the goal still need it? The summary and the failures are never put to the judge. A block is left out only when the judge gives "not needed" a probability of 0.9 or higher. In these measurements, the judge is Jev 1.13, the default at the time; they haven't been rerun with Jev 1.14.
limits: real Vitest, node:test and pytest output from synthetic projects plus 13 hand-written edge cases; goals and labels written by the authors; held-out goals labeled first and run once; judge Jev 1.13, not rerun on 1.14; measures what reaches the model, not task completion.

### 4. finding: In an observational retrospective, judge-based tool-output admission dropped nothing across 194 batches and 2,412 chunks yet consumed about 54.0% of recorded judge input tokens; judging was spent confirming that nothing needed trimming.
file: `kyrn/docs/08-jev-retrospective.md`
> - 194 批、2,412 个块。
> - 2,385 个 result、6 个 error、21 个 unknown。
> - `drop=true` 为 0；实际工具结果中也没有找到该功能的归档裁剪标记。
> - 输入 1,966,585 tokens，占已记录 Jev 输入约 54.0%。
file: `kyrn/docs/08-jev-retrospective.md`
> 这不是“Jev 应该删掉源码”的证据。多数候选可能确实应保留；问题是当前触发器花了大量成本去确认无需裁剪的内容。应先改进候选初筛与收益评估，不是为了制造节省而放宽删除阈值。
limits: observational backtest of the author's own retained histories (32 session files plus 15 run dirs, about 2026-09-20 to 09-21), not a causal experiment; no same-task no-judge control; recorded output tokens incomplete; samples may be development tasks rather than production.

### 5. finding: In the same retrospective, judge-driven forgetting shrank 3 of 11 candidates, saving about 27,654 characters in one projection, while a deterministic rule (a later re-read supersedes an older read) removed about 156,744 characters.
file: `kyrn/docs/08-jev-retrospective.md`
> Jev 11 个候选中选择 3 个 shrink（2 个 bash、1 个 delegate）；可重建的单次投影约少发 27,654 字符，不是 tokens，也不是跨所有后续请求的累计节省。
>
> 另有约 156,744 字符的旧读取替换来自“后续读取取代旧读取”的确定性规则，不能算作 Jev 收益。对这些裁剪的长期重读代价、缓存代价与正确性仍没有完整测量。
limits: characters not tokens, one reconstructable projection rather than cumulative savings; re-read cost, cache cost and correctness of the trims not measured; observational sample as above.

### 6. technique: Judge probabilities pass through a three-zone policy (no <= 0.2, yes >= 0.8); anything in between is "unsure" and falls to the caller's safe default, so only a confident wrong reading can cause harm.
file: `packages/kyrn-judge/src/policy.ts`
> * Policies turn probabilities into actions. The middle zone exists so a
>  * wrong-but-confident reading is the only way the judge can cause harm:
>  * anything the model is unsure about falls through to the caller's default.
file: `packages/kyrn-judge/src/policy.ts`
> export const DEFAULT_THRESHOLDS: Thresholds = { no: 0.2, yes: 0.8 };

### 7. technique: Every decision point runs off, shadow (judge called and logged, fallback returned) or active; new decision points start in shadow until their verdicts are compared with outcomes.
file: `packages/kyrn-judge/src/decision.ts`
> * - `off`: the judge is not called; the fallback is returned.
>  * - `shadow`: the judge is called and recorded, but the fallback is returned.
>  *   New decision points start here until their verdicts have been compared
>  *   with outcomes.
>  * - `active`: the judged outcome is returned unless the policy abstains or the call fails.

### 8. technique: Old tool results are shrunk (head and tail kept, middle replaced by a note) only in the outgoing request, only when context use crosses 50/70/85%, and the shrunk set only grows, so the cached prefix moves at most at those boundaries.
file: `packages/kyrn-judge/src/extension/features/forgetting.ts`
> * B2: old tool results are shrunk in the outgoing request, never in the
>  * session file, so nothing is lost and `/tree` still shows everything.
>  *
>  * Rewriting earlier context breaks the cached prefix from that point. So the
>  * set of shrunk results only grows at cache boundaries (when context use
>  * crosses a threshold) and is applied identically on every request between
>  * them. Rules first: a full re-read of a file supersedes the older read.
file: `packages/kyrn-judge/src/extension/features/forgetting.ts`
> 		thresholds: [50, 70, 85],
file: `packages/kyrn-judge/src/decisions/context-forget.ts`
>  * B2, active forgetting: is the full result of an old tool call still worth
>  * its tokens? The judge sees the call and its size, never the result body, so
>  * judging a 30K output costs a few dozen tokens.

### 9. technique: Long tool output (4000+ chars) is judged chunk by chunk before entering context; errors, source reads and the first and last chunk always pass, confident noise is archived behind a pointer, and a verdict later than 2 s lets the output in whole.
file: `packages/kyrn-judge/src/extension/features/admission.ts`
> * B1: long tool output is classified chunk by chunk before it enters the
>  * context, and confident noise (progress, repeated warnings, passing checks)
>  * is archived instead. Rules come first: errors, short output, images and
>  * source reads always pass, and the first and last chunk always stay because
>  * that is where commands put their summary and exit status.
file: `packages/kyrn-judge/src/extension/features/admission.ts`
> 		minChars: 4000,
file: `packages/kyrn-judge/src/extension/features/admission.ts`
> 		 * A verdict later than this is not worth holding the result for: the output goes in whole, the verdict is only
> 		 * recorded. In the owner's sessions 35 of 42 verdicts came within 2 s, the one that dropped anything in 0.4 s,
> 		 * and the 3 that came between 2 and 4 s dropped nothing, while 19 of 57 results waited the whole 4 s for a
> 		 * verdict that came later or never.
> 		 */
> 		waitMs: 2000,

### 10. technique: A learned lesson recalled 8 or more times that the end-of-turn judge never saw followed is retired; the user's latest correction retires lessons it contradicts.
file: `packages/kyrn-judge/src/extension/features/memory.ts`
> 		/** A lesson recalled this many times that the judge never saw followed is retired. 0 keeps every lesson. */
> 		retireAfter: 8,
file: `packages/kyrn-judge/src/extension/features/memory.ts`
> 					// A rule, not a question: recalled that often and never followed, it only holds a place another lesson could use.
file: `packages/kyrn-judge/src/extension/features/memory.ts`
> 		// The user's latest word wins: what it contradicts is retired, without asking.

### 11. finding: A passage-level prompt-injection question to a small judge, ported from another project, caught 70 of 79 planted attacks in 80 real web results vs 11 for a pattern scan, withholding 0 of 1,520 clean chunks at threshold 0.5.
file: `packages/kyrn-judge/src/decisions/tool-injection.ts`
>  * Ported from kerpopule/hermes-jev-skills (MIT, © 2026 Steve Darlow; `jevkit/webscreen.py`, `jevkit/rerank.py`). The question's wording
>  * is theirs and measured there: its clause about links and images took URL-exfiltration passages over 0.5 from 29 of
>  * 36 to 35 of 36, and in 80 real web results it caught 70 of 79 planted attacks against 11 for a pattern scan, with 0
>  * of 1,520 clean chunks withheld, at their threshold of 0.5 (mu withholds over it, so a judge with no opinion, at
>  * exactly 0.5, withholds nothing). Relevance is not asked: the model already chose what to
limits: measured in the source project (hermes-jev-skills), not in this repo; judge model and version not stated here.

### 12. finding: Prompt-cache reuse check: in 33 consecutive same-model requests, 30 had cache reads covering at least about 96% of the previous prompt; a low cumulative cached share mostly reflected new input, not lost prefix.
file: `kyrn/docs/07-cache-investigation.md`
> Read-only inspection found four surviving pi session files among ten ACP mappings.
> In the sampled 33 comparable consecutive same-model requests, 30 had nonzero cache
> reads covering at least approximately 96% of the previous prompt. This is a usage-based
> proxy for reuse, not a token-by-token payload comparison. All sampled requests used
> Codex OAuth (Sol/Astra); do not extrapolate these results to other providers.
limits: 33 requests from 4 session files; usage-based proxy, not payload comparison; one provider (Codex OAuth), not to be extrapolated; causes of the misses not proven.

### 13. idea: Judge an agent-harness feature by the chain verdict to action to later outcome; a valid verdict is not a correct one, less text sent is not less money, and a filter rate is not filter accuracy.
file: `kyrn/docs/08-jev-retrospective.md`
> 1. 账本有效答案不等于正确答案，active 不等于实际应用。
> 2. 少传文本不等于少付钱；还要算判断/Writer/重试、缓存损失、补读和任务耗时。
> 3. 筛选率不等于筛选准确率；被挡掉的信息可能包含关键证据。
