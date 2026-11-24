---
repo: reticlehq__reticle
url: https://github.com/reticlehq/reticle
commit: 401d915d2de3eaef53a07c45d7e16b5cae5d6050
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/token-efficiency.md, docs/prompt-capture.md, bench/FALSE-GREEN-SCORECARD.md, bench/METRIC.md, bench/agent-loop-and-replay.md, scripts/check-lossy-transforms.mjs, server/src/surface/tools/tool-surface.ts, server/src/surface/tools/read/snapshot-delta.ts, server/src/portal/session/output-budget.ts, bench/cli-false-green/AGENT-IN-THE-LOOP.md, bench/cli-false-green/SCORECARD.md, bench/harness-vs-agent/README.md, bench/diagnosis/LOCALIZATION-ABLATION.md, bench/honesty/README.md, bench/honesty/results.md, bench/TOOL-PROFILE.md, bench/CONFIDENCE.md, bench/INTENT-EFFECT.md, bench/METHODOLOGY.md, bench/JEV-SCORECARD.md, bench/pw-vs-reticle/MOAT.md, bench/first-drive/README.md, bench/UI-BUG-BENCH.md, docs/for-agents.md, docs/multi-agent-testing.md, docs/autodrive.md, skills/agentic-tdd/SKILL.md, skills/false-green-tests/SKILL.md, apps/e2e/harness-rules.md, engine/src/evidence/already-true.ts]
deepened: 2026-11-16
---
Reticle is a verification layer for coding agents: a dev-only SDK inside a running web or desktop app plus an MCP server that lets the agent look, act, observe and assert, returning a pass / fail / cannot-tell verdict with evidence. Its bench directory holds unusually candid measurements of tool-surface size against agent accuracy and token cost.

## Items

### 1. finding: Cutting an MCP server's advertised tools from 48 to a curated 12 with terse descriptions moved a gpt-4o agent from 129,882 tokens and 2/5 correct verdicts to 54,930 tokens and 5/5, with no detection capability changed.
file: `bench/agent-loop-and-replay.md`
> | **Reticle (core, terse)**    | **54,930**                 | **5 / 5** ✅     |
file: `bench/agent-loop-and-replay.md`
> | **core (curated)** | 12    | **69,956**  | **4 / 5**        |
file: `bench/agent-loop-and-replay.md`
> | Reticle (full — old default) | 129,882                    | 2 / 5            |
file: `bench/agent-loop-and-replay.md`
> **Reticle now wins Layer B on accuracy** — the only tool that gets all five right, including missing-modal (which both `full` and the first `core` run failed) and the control (no false positive). The arc: **full 130k @ 2/5 → core 70k @ 4/5 → terse-core 55k @ 5/5.** Token cost fell from ~4× Playwright to ~1.7×, and accuracy went from worst to best — **entirely from the agent-facing contract (profile + terse defs); no detection capability was added or changed.**
file: `bench/agent-loop-and-replay.md`
> Root cause located: Reticle advertises **48 tools** by default, and the tool _definitions_ are re-sent to the model **every turn** — ~14.6k tokens/turn vs Playwright's ~3.8k (23 tools) and DevTools' ~5.3k (29 tools). Over ~11 turns that alone is ~160k tokens, and the bloated surface makes the model wander (more turns, worse verdicts).
limits: 5 scenarios, one model (gpt-4o), max 14 turns; "single 5-cell runs are noisy (±1 verdict)"; document marked a historical record with retired profile names, numbers "from the gpt-4o-era run".

### 2. finding: Going below the hot set hurts: an 8-tool cut used 41,202 tokens but scored 3/5, and deferring all tools behind two meta-tools (305 tok/turn of definitions) scored 2/5 as gpt-4o bailed early or flailed rediscovering tools.
file: `bench/agent-loop-and-replay.md`
> | core, 8-tool ultra-lean                      | 8     | 41,202      | 3              |
file: `bench/agent-loop-and-replay.md`
> | **dynamic (2 meta)**  | **305**       | **2**          | 33,651            |
file: `bench/agent-loop-and-replay.md`
> **The mechanism works; the accuracy does not — with a model that isn't built for it.** Pure `dynamic` is by far the cheapest per-turn surface, but gpt-4o **bails** (gives a premature verdict in 2 turns without verifying — hidden-api-500) or **flails** (12–14 turns rediscovering tools, then misses — console-error, missing-modal), landing at **2/5**.
limits: gpt-4o only, 5 scenarios, naive OpenAI chat-completions loop "with no such scaffolding"; authors expect on-demand loading to win with an on-demand-native client or a large catalog; single runs noisy (±1 verdict).

### 3. idea: Evaluate an agent tool with a real model choosing every call, not only with a scripted expert recipe; rich outputs that win the scripted ceiling are re-fed every turn and can make the real loop costlier and less accurate.
file: `bench/agent-loop-and-replay.md`
> **This inverts Layer A.** In Layer A (scripted), Reticle led detection (RCR 1.0) at competitive observation cost. In Layer B (a real agent), **Reticle is both the most expensive (~4×) and the least accurate.**
file: `bench/agent-loop-and-replay.md`
> Layer A rewards a tool for seeing everything in one rich look; Layer B punishes exactly that, because the agent pays for the richness again every turn and can drown in it.

### 4. finding: Asking narrow questions instead of returning the page cut observation cost: a find+observe+assert loop is ~100 tokens versus ~7,300 for a Playwright MCP snapshot; full tree versus full tree the gap is only ~1.8x.
file: `docs/token-efficiency.md`
> | **Reticle, a full verify loop** (`look` find + `observe` + `assert`)          |   **~100** |
file: `docs/token-efficiency.md`
> **Result on this page:** the common Reticle loop is **~73× leaner** than Playwright MCP's per-step snapshot (100 vs ~7,300 tokens).
file: `docs/token-efficiency.md`
> - **Full-tree vs full-tree, the gap is modest (~1.8×):** Reticle `full` (4,144) vs Playwright's with-refs snapshot (~7,300). Reticle collapses generic wrapper nodes, but both include every list item. If you force Reticle to dump the whole page each step, you don't save much.
file: `docs/token-efficiency.md`
> - One page, one tool, char/4 token proxy: directional, not a benchmark suite. Absolute numbers vary by page; the _ratio_ is the point.
limits: one page (bench app with 1,000-item list), char/4 token proxy, "directional, not a benchmark suite"; Playwright measured via ariaSnapshot() as a stand-in; tool-output tokens only.

### 5. finding: Diffed re-reads: after a one-row change on a 150-row table a delta costs 65 tokens versus 4,246 for a full re-snapshot, and 17 when nothing changed.
file: `docs/token-efficiency.md`
> | Full re-snapshot (150-row table)   | **4,246** |
> | `diff:true` after a one-row change |    **65** |
> | `diff:true` when nothing changed   |    **17** |
limits: one representative dashboard in a regression test, char/4 proxy; doc says every absolute number in the schema section is "a dated reading, not a current value".

### 6. technique: Snapshot deltas are cached per session/scope/mode and invalidated on route change; the diff keys lines without ref and focus but emits the original line with its ref so the agent can act on it, and reports focus moves separately.
file: `server/src/surface/tools/read/snapshot-delta.ts`
> * Pure decision (`snapshotDelta`) + a small route-invalidated cache (`SnapshotCache`). A route change
>  * invalidates the prior snapshot (a diff across pages would be meaningless), so the next snapshot
>  * returns full — never a misleading cross-page delta.
file: `server/src/surface/tools/read/snapshot-delta.ts`
> * full snapshot had to be taken anyway. The diff call cost tokens and bought nothing. One helper, two
>  * callers, opposite requirements — so this path keeps the ref-stripped line as the KEY and emits the
>  * ORIGINAL line with its ref.

### 7. finding: In a deterministic 88-bug injection benchmark (86 real, 2 traps), the in-app tool caught 85/88 with 1 false green versus Playwright 59/88 with 29 false greens; re-deriving it after 615 commits inverted the published bytes-per-bug comparison.
file: `bench/FALSE-GREEN-SCORECARD.md`
> | Bugs caught                               | **85 / 88** |     59 / 88 |
file: `bench/FALSE-GREEN-SCORECARD.md`
> | **False greens** (broken but reported OK) |  **1 / 88** | **29 / 88** |
file: `README.md`
> The benchmark injects an 88-bug registry into a controlled app: 86 real regressions and 2 false-positive traps.
file: `bench/FALSE-GREEN-SCORECARD.md`
> Between the two, 615 commits touched the harness, the fixture app, the SDK or the server, and the recorded figures were never re-derived: detection moved 86 → 85 for Reticle and 60 → 59 for Playwright, and the per-bug output figure **inverted** — Reticle was published as the leaner of the two at 4,134 B against 7,899 B, and measures 9,261 B against 5,849 B here.
limits: detection only, no LLM in the loop ("is the signal available"), each tool's native check, one controlled fixture app built by the authors; whether an agent uses the signal is a separate run; parity on observable classes, wins only inside-the-app classes.

### 8. finding: Replaying a recorded flow deterministically with no model costs ~175 tokens per clean run (~237 when it catches a regression) versus ~30,249 for an LLM re-driving the flow every run.
file: `bench/METRIC.md`
> | **Reticle replay (clean pass)** | **~175** | deterministic, no LLM → **173× / 184×** |
> | **Reticle replay (catches a regression)** | **~237** | deterministic, names the broken anchor + fix → **128× / 136×** |
file: `bench/METRIC.md`
> | Playwright MCP | ~30,249 | LLM re-drives every run (Layer B) |
limits: clean flows 4/4, selector-removal regressions 3/3, dead-handler regressions 2/2; competitor figure comes from the gpt-4o Layer B run.

### 9. technique: The default MCP surface advertises only the hot verify loop plus a discover tool and a run-by-name tool, keeping cold tools one call away; it deliberately includes a tool that can conclude, because without one the loop on a healthy app ran to the turn cap.
file: `server/src/surface/tools/tool-surface.ts`
>  * Advertised tool DEFINITIONS are re-sent to the model on every turn, so the surface is a per-turn
>  * cost that compounds across a loop, and fewer tools also makes the model wander less. What ships is
>  * the verify loop (navigate→look→act→observe→assert, with direct network + console + state)
>  * advertised directly, plus two meta-tools — `reticle_tools` to discover and `reticle_run` to invoke
>  * — that keep every other tool exactly one call away.
file: `server/src/surface/tools/tool-surface.ts`
>   // expensive thing on this surface. The cause is compositional rather than behavioural: every other
>   // tool here answers "here is more to look at", and none of them can say "there is nothing more". On
>   // a healthy app — which is most runs — that is a loop with no exit, and it runs to the turn cap.

### 10. technique: Tool results are capped by default (200 events) and carry a cost hint with bytes, droppedOldest and a scoping recommendation; contradiction detection runs over the unbudgeted window so trimming for tokens never hides a finding.
file: `server/src/portal/session/output-budget.ts`
> export const DEFAULT_QUERY_LIMIT = 200;
file: `server/src/portal/session/output-budget.ts`
>  * Capping is safe for accuracy — and that is the only reason it is allowed. Contradiction detection
>  * runs over the FILTERED-BUT-UNBUDGETED window (see `observe-tools.ts`), so a finding can never
>  * disappear because the timeline was trimmed for tokens. What the cap changes is how much of the
>  * timeline is printed, never what was examined.

### 11. technique: A lint-time guard forces every export in an agent read-path module to be classified by how it declares data loss (report, marker, signal, none, or accepted silent), after three separate silent-truncation bugs produced false greens.
file: `scripts/check-lossy-transforms.mjs`
> //   Any transform that can drop, truncate, or shape-coerce data on a path an agent reads must
> //   report that it did, in a machine-readable way the consumer can detect.
file: `scripts/check-lossy-transforms.mjs`
> // The rule was broken three separate times, each found by hand and fixed in isolation: the ring
> // buffer dropped events so an agent got a confident false negative; the offline queue dropped events
> // during a bridge blip while the ledger still read clean; capDepth coerced a Map to `{}` with no
> // marker, immediately upstream of the one function that gets this right.

### 12. instance: Verdicts are tri-state and only "yes" passes; a check that cannot decide returns "unknown" with a reason instead of a quiet green, and cheaper changes ship only with evidence verdicts stay correct. (unmeasured)
file: `README.md`
> - **Says when it cannot tell.** Only `yes` is a pass. A check that cannot decide returns `unknown` with the reason. It never gives a quiet green.
file: `AGENTS.md`
> 14. Accuracy comes before tokens. A change that makes Reticle cheaper ships only with a measurement that shows its verdicts are still correct. A false verdict costs more than every token it saves.

### 13. instance: A prompt-submit hook in each coding agent's config captures every user prompt (redacted) so verdicts are checked against what the user asked, rather than relying on the agent to declare the request. (unmeasured)
file: `docs/prompt-capture.md`
> A verdict is checked against what the user asked for. An agent tells Reticle the request only when it remembers to, so `reticle init` installs a hook that hands over each prompt before the agent reads it.

### 14. finding: Handing a fix-it agent the file:line of the failing element cut tool calls from a mean of 22.0 to 12.0 (-45%) with fix rate unchanged at 6/6; adding a structured cause (10, n=1) or a fix hint (11, n=1) did not resolve beyond noise.
file: `bench/diagnosis/LOCALIZATION-ABLATION.md`
> | **total per run** | 23, 21 (mean **22.0**) | 11, 13 (mean **12.0**) | **−45%** |  |
> | **fixed correctly** | **6 / 6** | **6 / 6** | no change |  |
file: `bench/diagnosis/LOCALIZATION-ABLATION.md`
> | C — + structured cause   |      10 (n=1) |     −55% |
> | D — + next-step fix hint |      11 (n=1) |     −50% |
file: `bench/diagnosis/LOCALIZATION-ABLATION.md`
> **The honest reading of the whole table: the pointer is the effect.** B vs A is a resolved, repeated result (two runs each, −45%, spread ±2). Everything after the pointer — the cause, the fix hint — is at or below what this experiment can resolve. Anyone quoting C or D as separate wins is over-reading n=1.
file: `bench/diagnosis/LOCALIZATION-ABLATION.md`
> What this measurement therefore supports: **−52% on a well-structured codebase the agent can navigate.** Whether the effect is larger on a badly-organised one is unmeasured, and cannot be measured here. Anyone quoting the number should quote that scope with it.
limits: 3 bugs x 2 conditions x 2 runs; fourth bug dropped as invalid (hand-written bug report contradicted the injection); one 34-file well-named fixture; C and D n=1; an earlier -61% was withdrawn because condition B had been given the fix site rather than what the tool emits; the doc itself also quotes -52% for the same comparison.

### 15. idea: A pointer should be what the tool can actually emit, and a hand-written problem statement can silently invalidate an agent eval; derive bug reports from the injection, since agents given a wrong statement "find a different wrong answer faster".
file: `bench/diagnosis/LOCALIZATION-ABLATION.md`
> An earlier run of this table reported **−61%**, because condition B for `signal-contract-violation` was handed `store.ts:99` — the line that actually needed changing. **Reticle cannot produce that.** It reports where the acted control is rendered (`Deployments.tsx:74`); the cause is a store method one hop away. Giving the agent the fix site measured a tool we do not have.
file: `bench/diagnosis/LOCALIZATION-ABLATION.md`
> This is also the one place in the suite where a bug report was authored by hand rather than derived from the injection, which is exactly where this class of error gets in. A bug report should be generated from what `apply()` does, not written from memory of what it was supposed to do.

### 16. finding: With a model judging four CLI build scenarios cold, plain bash, an inline verification skill and the verifier tool all caught 3/3 defects with 0 false greens; only the tool arm failed the healthy control (1/1 false positive) because its default exclusion list hid `dist/`.
file: `bench/cli-false-green/AGENT-IN-THE-LOOP.md`
> | defects caught      |    3/3 |     3/3 |      3/3 |
> | **false greens**    |  **0** |   **0** |    **0** |
> | **false positives** |    0/1 |     0/1 |  **1/1** |
file: `bench/cli-false-green/AGENT-IN-THE-LOOP.md`
> Any pitch resting on "agents carelessly believe `exit 0`" should be retired. They do not, when asked plainly and when they have no reason to want a particular answer.
file: `bench/cli-false-green/AGENT-IN-THE-LOOP.md`
> **The agent had no stake in the answer.** It was asked to judge somebody else's build, cold. The failure mode this product exists to catch is an agent that has just spent six turns writing a fix and wants it to have worked — and this project has a recorded instance of exactly that, a run reasoning its way to _"spaces are trimmed, valid part is used. VERDICT: FIXED"_ against a submit button that was still enabled.
limits: three defects and one control per arm; the author calls the design flawed because the agent had no stake in the outcome (motivated self-verification experiment not run); model not stated in the file.

### 17. finding: Deterministic CLI false-green corpus: trusting the exit code caught 1/8 defects with 7 false greens; a "declare, snapshot, run, diff, refuse the exit code" discipline with no package caught 8/8; the adapter first caught 6/8, then 8/8 after two fixes.
file: `bench/cli-false-green/SCORECARD.md`
> | Caught           |     1 / 8 |  **8 / 8** | **8 / 8** |
> | **False greens** |     **7** |      **0** |     **0** |
> | False positives  |     0 / 2 |      0 / 2 |     0 / 2 |
file: `bench/cli-false-green/SCORECARD.md`
> **`discipline` is the Phase −1 skill with no package at all** — declare the path, snapshot, run, diff, refuse the exit code as evidence. It caught everything.
file: `bench/cli-false-green/SCORECARD.md`
> - The corpus has not grown since the first run, and a score that moved because two arms were fixed is weaker evidence than a score that held while the corpus grew. The next honest move is more defects, not another point.
limits: eight defects and two controls, no model in the loop; one arm's predicate and one adapter summary were changed after the first run (named in the file); registry written before the first run.

### 18. finding: Replacing the LLM driver of an exploration loop with a select-only model fed deterministically enumerated candidates ran 17.5 s vs 62.7 s and $0.001233 vs $0.2530 per drive, proving 8, 9, 8 actions vs 3, 6, 5; most of the gap is driver design, not model quality.
file: `bench/JEV-SCORECARD.md`
> | Wall clock              |                        62.7 s |         **17.5 s** |
> | Cost per drive          |                       $0.2530 |      **$0.001233** |
file: `bench/JEV-SCORECARD.md`
> | **Actions PROVED**      |                       3, 6, 5 |        **8, 9, 8** |
file: `bench/JEV-SCORECARD.md`
> **Most of the proved-rate gap is driver DESIGN, not model quality.** The Jev driver declares a consequence before every single action, because it was built to — it asks a second typed question ("if this works, what should the app be observed to do?") and puts the answer in `until`. The Anthropic driver is told to do the same thing in its system prompt and does it inconsistently. An Anthropic driver rebuilt with the same discipline would close most of this column.
file: `bench/JEV-SCORECARD.md`
> It **cannot emit a tool call**, so every candidate is built here, deterministically, from the snapshot's own interactive refs. That is the point rather than the limitation: **a driver that cannot name an element that is not on the page cannot hallucinate one**, and a test pins exactly that.
limits: one app, n=3 per arm, medians; both arms end on the 24-step budget (not completion); evidence grade is "presence", the weakest tier; marked historical (runner retired); first published version mispriced the LLM arm and claimed 308x; flow quality not measured.

### 19. idea: The model chooses what to try and a deterministic engine decides what happened; a run summary should be derived from calls and verdicts rather than narrated, since the driving model is "the one witness with a motive" to round unknown up to worked.
file: `docs/autodrive.md`
> **It does not decide whether your app is correct.** The model chooses what to _try_; the engine decides what _happened_, from what it recorded. A model that graded its own driving would be scoring its own homework, and its verdict would be unfalsifiable. So the summary it writes is an account of what it drove, and nothing downstream grades from it.
file: `bench/JEV-SCORECARD.md`
> It **cannot write prose**, which is why `explore`'s summary is now DERIVED from the calls made and the verdicts returned rather than narrated by the driver. That is better than a narration, not a substitute for one: a model summarising its own drive is the one witness with a motive to round `unknown` up to "worked".

### 20. technique: Predicates that read live state (element, text, route, store) are evaluated before the action; if the declared consequence already held, the verdict is UNKNOWN ("already_true") rather than a pass, and a green resting only on hidden elements carries a caveat.
file: `engine/src/evidence/already-true.ts`
>  * So these are the kinds worth evaluating BEFORE the act, to find out whether the green means
>  * anything.
file: `engine/src/evidence/already-true.ts`
>     // One extra query on the act path buys `already_true`, reported as UNKNOWN with the reason
>     // rather than as a pass. The fallback removed a false red; this is what stops it becoming a
>     // false green, and that is the trade this codebase never makes.
file: `engine/src/evidence/already-true.ts`
> export const HIDDEN_MATCH_NOTE =
>   'the declared consequence held only on a hidden element: a text or element check matches DOM ' +

### 21. finding: Attaching a coverage / integrity / evidence-grade block to green verdicts took the false-green rate over 4 caveat scenarios from 100% to 0% with no over-flagging on a clean control, and made greens CI-gateable.
file: `bench/honesty/results.md`
> **False-green rate over 4 caveat scenarios: v2.1.0 = 100% v2.2.0 = 0%.** Control: v2.2.0 keeps a clean green clean (no over-flagging). CI gate (`grade ≥ net AND integrity clean`) on the presence-only green: **v2.2.0 REJECTS** it (grade presence below required net); **v2.1.0 cannot gate at all** — it has no honesty block to gate on.
file: `bench/honesty/results.md`
> - The v2.1.0 = 100% is partly **definitional**: v2.1.0 has no honesty machinery, so it _cannot_ disclose these caveats. That is precisely the improvement — the machinery did not exist and now does.
limits: four hand-authored scenarios plus one control, real wire-shaped events and the shipped functions; deterministic, no agent; the 100% baseline is partly definitional.

### 22. finding: Capability split on UI bugs: on six visually broken but DOM-present bugs all three tools tied 6/6 (competitors must author 117-259 tokens of probe JS); on UI-versus-store desync only the in-app tool caught 2/2, the others 0/2.
file: `bench/UI-BUG-BENCH.md`
> | **detection** | **6/6** | **6/6** | **6/6** |
file: `bench/UI-BUG-BENCH.md`
> | cursor-missing | ✓ 225 tok | ✓ 272 tok (+117 JS) | ✓ 49 tok (+117 JS) |
file: `bench/UI-BUG-BENCH.md`
> | theme-violation | ✓ 280 (native `offTheme`) | ✓ 399 (**+259 JS**) | ✓ 35 (**+259 JS**) |
file: `bench/UI-BUG-BENCH.md`
> | **detection** | **2/2** | **0/2** | **0/2** |
file: `bench/UI-BUG-BENCH.md`
> The honest meta-finding: **Reticle's unique capability is detecting UI-vs-state desync.** Everything a user can see (DOM, computed style, network) is parity with any evaluate-capable tool. That precise boundary — not an inflated "Reticle wins everything" — is the value of this dataset.
limits: scripted probes, not a model choosing; two desync instances; the store is not exposed on a global in the fixture; o200k token proxy; an earlier run had apparatus errors corrected before reporting.

### 23. finding: The per-turn tool-definition tax of the default MCP surface fell from 9,797 to 2,832 tokens (vs 3,725 and 5,116 for two incumbents), the last step by dropping the advertised outputSchema while still returning structuredContent.
file: `bench/CONFIDENCE.md`
> - **The MCP schema tax — now a WIN, having started as the sharpest criticism.** Measured live, all servers one run: our default is **2,832 tok** vs playwright-mcp 3,725 and chrome-devtools-mcp 5,116 — **0.76× the incumbent**, i.e. cheaper. It began this build at 9,797 (2.63×); a compact predicate took it to 6,559, then dropping the advertised outputSchema on lean profiles took it below Playwright. The typed object still travels as `structuredContent` (verified live + a pinned SDK test); only optional client-side validation is dropped. Our `dynamic` profile is 282 tok, 13× cheaper than Playwright.
file: `bench/first-drive/README.md`
> Neither surface advertises the whole registry. The advertised count is capped because editors budget tools across every connected MCP server (Cursor allows 40 in total); everything omitted stays callable through `reticle_run { tool, args }` and stays listed by `reticle_tools`.
limits: one run per server; table dated 2026-07-24 and not re-run; a later first-drive measurement (2026-08-19, 4-chars-per-token proxy) reports 5,378 tokens/turn for an 18-tool default, so the figures disagree across dates.

### 24. idea: An eval harness must not report a failure the transport could explain: outcomes are pass, fail or INCONCLUSIVE, mirroring the product rule of UNKNOWN when evidence is absent rather than negative; four of four unreliable gate results were harness artifacts.
file: `apps/e2e/harness-rules.md`
> Four of four were harness artifacts presented as product defects. Two of them cost a full
> investigation each.
file: `apps/e2e/harness-rules.md`
> Three outcomes, not two. A fixture that never got a bridge was **never tested**, and reporting that
> as a failure is how a correct SvelteKit install became a bug report. `INCONCLUSIVE` names the
> transport and asks for a re-run.
file: `apps/e2e/harness-rules.md`
> A connection per call hides exactly the failures worth catching: reconnect storms, dormancy, the
> handshake replay, stale tool catalogs, and every outage that only shows up on a link that has been
> alive long enough to lose.

### 25. idea: Agent-eval graders need a negative control: score the identical transcript against a clean build as a false alarm, set the noise floor from observed run-to-run spread rather than a constant, and refuse to conclude from one run.
file: `bench/INTENT-EFFECT.md`
> 2. **A catch requires ground truth to say the defect is LIVE.** `stepsToCorrect` scores a catch only when `injected` is true. The _identical transcript_ on a clean app scores `caught: false` and is counted as a **false alarm** instead. That is the negative control, and it is a test: `scores the SAME transcript as a false alarm when the defect was not injected`.
file: `bench/INTENT-EFFECT.md`
> The noise floor is the **observed spread across runs within an arm**, not a constant typed into the file — a constant would be a claim about how variable a real LLM loop is, made by somebody who has not run one. With fewer than two runs per arm the spread is unobservable, so the pass reports `inconclusive` and says to re-run with more.
file: `bench/INTENT-EFFECT.md`
> `pnpm bench:intent-effect` still runs. It checks the one thing it can — that ground truth still injects into the fixture — writes the artifact recording exactly which arms are absent, prints what it could not measure and why, and **exits non-zero**. A pass that measured nothing must never look like a green.

### 26. idea: Benchmark bugs tend to flatter the author's tool; record each correction in the open (a "10x faster" claim that inverted to 2.4 s vs 3.6 s, a mispriced 308x that became 205x, snapshot diffs that needed volatile tokens stripped).
file: `bench/CONFIDENCE.md`
> - **Speed: Playwright is FASTER, 2.4 s vs our 3.6 s per bug.** The old "10× faster" figure was a harness artifact — a diagnostic string built eagerly on every run containing an `innerText` read of an element that only exists after a failed login, so all 170 runs paid Playwright's 30 s default. Built lazily, the honest gap inverts.
file: `bench/JEV-SCORECARD.md`
> **3.6x faster, 205x cheaper, same number of flows, and it proves roughly twice as much per drive.**
file: `bench/JEV-SCORECARD.md`
> **The first published version of this table priced the Anthropic arm at $0.3795 and claimed 308x.** That was wrong, in our favour, because the price table carried $3/$15 per MTok — Sonnet 4.6's rate — while the arm actually drives claude-sonnet-5 at $2/$10.
file: `bench/METHODOLOGY.md`
> 1. **Snapshot byte-diff was noise-prone.** All three tools embed volatile per-session tokens (Reticle: session id / timestamps / `cost`; Playwright: a timestamped console-log _filename_ + `ref=eN` ids; DevTools: `uid`/`msgid`). Naive equality made Playwright appear to "detect" the layout-shift regression when the only difference was a log filename timestamp. Fix: `normalize()` strips volatile tokens before diffing, so a difference reflects real structure. Result: Playwright no longer false-detects CLS.

### 27. instance: Claims are published in a per-claim confidence table (HIGH repeated and controlled, MEDIUM once or uncontrolled, LOW argued, NONE tried and could not) with a measurement date, and a planned fix-hint feature was measured and dropped. (unmeasured)
file: `bench/CONFIDENCE.md`
> Every row is generated from an artifact on disk or names the run that produced it. **HIGH** means repeated and controlled. **MEDIUM** means measured once, or measured without a control. **LOW** means argued but not measured. **NONE** means we tried and could not.
file: `bench/CONFIDENCE.md`
> And row 6 is the one worth reading twice: **a planned feature was measured and dropped.** That is the posture this table is meant to preserve. A benchmark whose only function is to justify what was already going to be built is not a benchmark.

### 28. instance: In agent-loop cost comparisons every arm gets the same prompt-cache breakpoint on its tools and system prompt; a multi-turn cell with zero cache reads is treated as unmeasured for cost, not as expensive. (unmeasured)
file: `bench/METHODOLOGY.md`
> **Prompt caching (Layer B).** Every arm sends its tool block and system prompt with a `cache_control: {"type":"ephemeral"}` breakpoint — identical placement for all three servers, in one shared code path, because all three re-send their own schemas on every turn.
file: `bench/METHODOLOGY.md`
> A multi-turn cell with `token_cache_read: 0` means caching did not engage — treat that run as unmeasured for cost, not as an expensive result.

### 29. finding: Sharing one headless browser across parallel agents via isolated leased contexts ran 16 verification flows in 5.2 s instead of 35.4 s sequentially (6.78x) on 8 contexts; plain Playwright newContext pooling gets 4.08x.
file: `docs/multi-agent-testing.md`
> **Measured** (`bench/harness/multi-agent-throughput.mjs`): 16 verification flows that take **35.4s** one-at-a-time finish in **5.2s** across 8 leased contexts on a single Chromium (**6.78× faster**, ~30s saved per batch), with all 8 contexts live at peak.
file: `bench/CONFIDENCE.md`
> | 10 | Concurrency | 6.78x pooled — but Playwright's own `newContext` gets 4.08x | **HIGH**, and it is _not_ a differentiator; the README says so |
limits: one machine; the authors state it is not a differentiator over Playwright's own context pooling.

### 30. finding: Delegating whole-app verification to a cheap platform harness cost ~$0.15 per run vs $1.41 and $0.99 for a Sonnet agent driving the tools itself, but found 2, 4, 2 of 23 planted defects vs 9 and 3; run-to-run variance stayed large.
file: `bench/harness-vs-agent/README.md`
> | `agent-app` (two runs) | 9, 3 | B01 B02 B03 B05 B06 B12 B15 B19 B22 | 1.41, 0.99 | 200s, 162s |
file: `bench/harness-vs-agent/README.md`
> | `harness-app`, with crawl, reconcile and the pagination check | 2, 4, 2 | B02 B07 B10 B11 B22 | ~0.15 | ~80s |
file: `bench/harness-vs-agent/README.md`
> - **defects**: ground-truth IDs the run's report identified. A model judges, but every credit must quote the report, and a credit whose quote is not in the report is dropped mechanically.
file: `bench/harness-vs-agent/README.md`
> Ground truth: 23 defects (`reticle-fixtures/.../bench-harness/GROUND-TRUTH.md`). Each Harness row is three consecutive whole-app runs from an empty memory (no flows, lessons or plans), flows kept between runs 2 and 3. The calling agent is Sonnet in every arm.
limits: one fixture with 23 planted defects; agent arm two runs, harness arms three; harness decisions are billed on the platform and not in the dollar column; the judge reads only the final report; "One run is an anecdote".

### 31. instance: Test-first for agents: the expected consequence is an argument of the action call, so it is fixed before the result is seen; the agent must see red first, re-run the same call unchanged, and never assert on absence alone. (unmeasured)
file: `skills/agentic-tdd/SKILL.md`
> The whole value of test-first is that the oracle is written while you still do not know the answer. An expectation written **after** seeing the result can always be adjusted into agreeing with whatever happened, and an agent is especially good at that adjustment. It will find a reading of the output under which the code it just wrote is correct.
file: `skills/agentic-tdd/SKILL.md`
> Write the smallest change that makes it hold, then re-run **the same call, unchanged**. That last word is the discipline: editing the predicate to match what you built converts TDD into narration. If the assertion has to change, say out loud why the original expectation was wrong.
file: `skills/false-green-tests/SKILL.md`
> **1. The assertion cannot fail.** Read the test the user trusts. If it only asserts absence (no console error, no thrown exception, no rejected promise) it passes on a control wired to nothing. A dead button throws nothing, fires nothing, and changes nothing. Prove it in the app instead:

### 32. instance: Agent-facing docs: every page is served as raw Markdown with a pointer to an llms.txt index and a block of agent instructions prepended, so one fetch orients the agent; agents are told to read the small index before the full dump. (unmeasured)
file: `docs/for-agents.md`
> Every Markdown page is prepended with two things before its content, so a single fetch orients you without a second call:
file: `docs/for-agents.md`
> Start with `llms.txt`. It is small enough to read in full and tells you which single page answers the question, which is almost always cheaper than pulling `llms-full.txt`.

### 33. instance: An exploring harness replays every saved flow deterministically first and spends model budget only on journeys nobody has proved; a drive that saved nothing is reported as having proved nothing. (unmeasured)
file: `docs/autodrive.md`
> With no persona, anything already recorded is **replayed**, deterministically, with no model call at all, and only the gaps are driven (see the plan below).
file: `docs/autodrive.md`
> So the drive is a one-off: pay for it once, and the journeys it recorded become the regression suite every later run replays. That is why the harness is told to record as it goes, and why a drive that saved nothing is reported as having proved nothing, however long it ran.

### 34. finding: Dropped defaulting every missing argument in a browser upload tool; it uploaded an invented placeholder file and returned ok, so every signal told the agent the document was processed. It now refuses unread or silently dropped keys (the case to avoid)
file: `CHANGELOG.md`
> Every field of the uploaded file was defaulted, so a call whose arguments used a key `upload` does not read built a small placeholder text file, uploaded that, and returned ok. The server answered 200, the interface refreshed, and every signal available to the agent said the document had been processed. It now refuses when nothing it reads was supplied, and when a key was supplied that it would silently drop — the second is the more dangerous of the two, because the right filename arriving attached to invented bytes is harder to notice than no file at all.
limits: none stated

### 35. instance: Dropped keeping a capabilities tool unadvertised behind an extra hop, because a tool an agent must already know about never gets called; now advertised at about 325 tokens, as a bet that orientation replaces exploratory snapshots (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> Reaching it previously meant an extra `reticle_run` hop plus already knowing it existed, which is the fifth time this surface has met the rule it writes down: a tool an agent must already know about is a tool that never gets called. The cost is honest and is not the bargain [#262](https://github.com/reticlehq/reticle/issues/262) argued for: measured, its description plus schema is nearer 325 tokens than the sub-average figure that issue quoted, and it is a straight `+1` to a deliberately lean default rather than a swap, because the tools proposed for demotion were never in the default set. It is a deliberate bet that orientation replaces exploratory snapshots, which are among the most expensive calls an agent makes, and the entry to revert if that does not show up.

### 36. finding: Isolating description trimming: with the same 12 curated tools, first-sentence descriptions cut tool-definition cost 7.2k to 6.1k tok/turn and moved gpt-4o from 69,956 tokens at 4/5 to 54,930 at 5/5.
file: `bench/agent-loop-and-replay.md`
> The lean `core` def cost is **schema-dominated** (~5.6k of 7.2k tok/turn is the input schemas; only ~1.3k is descriptions). Stripping schema field-descriptions would save ~1.6k but removes the param/enum guidance that helped the agent reach the right call — too risky. So the safe lever: advertise only the **first sentence** of each tool description on lean profiles (purpose only; param-level schema guidance kept intact). `core` def cost: 7.2k → **6.1k tok/turn**.
file: `bench/agent-loop-and-replay.md`
> | core, desc-trim                              | 12    | 69,956      | 4              |
> | core, terse desc                             | 12    | 54,930      | 5              |
> | **core, terse desc + schema-trim (shipped)** | 12    | **46,540**  | 4              |
file: `bench/agent-loop-and-replay.md`
> **Caveat:** single 5-cell runs are noisy (±1 verdict). Tight numbers need multi-run averaging; the direction (full → lean halves tokens and lifts accuracy; below-12-tools regresses) is robust. Shipped: `core` = the 12-tool lean profile; lean profiles advertise terse tool + parameter descriptions. Agents should run `RETICLE_TOOL_PROFILE=core`.
limits: one model (gpt-4o), 5 scenarios, max 14 turns, single runs; authors say runs are noisy by ±1 verdict and attribute the 5-vs-4 swing after schema-trim to run-to-run variance; historical record with retired profile names.

### 37. finding: Adding two on-demand meta-tools to the 12-tool hot set (hybrid) made gpt-4o worse and costlier: 3/5 at 61,836 tokens versus 5/5 at 54,930 for the 12 tools alone.
file: `bench/agent-loop-and-replay.md`
> | core terse (12)       | 5,638         | **5**          | 54,930            |
file: `bench/agent-loop-and-replay.md`
> | **hybrid (12 + 2)**   | ~5,900        | 3              | 61,836            |
file: `bench/agent-loop-and-replay.md`
> **The mechanism works; the accuracy does not — with a model that isn't built for it.** Pure `dynamic` is by far the cheapest per-turn surface, but gpt-4o **bails** (gives a premature verdict in 2 turns without verifying — hidden-api-500) or **flails** (12–14 turns rediscovering tools, then misses — console-error, missing-modal), landing at **2/5**. `hybrid` is the worst of both: the meta-tools tempt the model to explore (more turns) on top of core's def cost → **3/5 @ 62k**.
limits: gpt-4o in a naive OpenAI chat-completions loop with no discovery scaffolding; 5 scenarios, single runs (±1 verdict noise); authors expect on-demand loading to do better in a client built for it (e.g. Claude Code); profile names now retired.

### 38. finding: Suite replay verdict cost was re-measured after the verdict began naming contradictions and unreached routes: 47 tok became 365 tok at K=2 and 483 at K=4, so the advantage over LLM re-drive fell from 2574× to 251×.
file: `bench/SCORECARD.md`
> | Suite verify, K=2 | 47 tok (1287×) | 68 tok (890×) | **365 tok (166×)** | the verdict now names unreached routes, contradictions and shared-session isolation |
> | Suite verify, K=4 | 47 tok (2574×) | 68 tok (1779×) | **483 tok (251×)** | same; about 60 tok per added flow, so **sub-linear in K**, not constant |
file: `bench/SCORECARD.md`
> **Quote the 2026-10-06 column.** Read-cost is no longer flat in K: the verdict now reports per-flow contradictions and what the suite never reached, which is what makes it worth reading, and it costs about 60 tokens a flow. Against re-driving each flow with an LLM (~30k a flow) the ratio still grows with suite size, but it is 251× at four flows, not 1779× or 2574×.
limits: K=2 and K=4 flows only; the denominator is an LLM re-drive (~30k tokens a flow, a hardcoded figure), not a compiled Playwright suite; the 47-token and 68-token figures are superseded by the 2026-10-06 column.

### 39. finding: Against a compiled Playwright suite rather than an LLM re-drive, deterministic replay has no token advantage (the suite re-runs for zero tokens) and the compiled suite was faster in wall time on 4 flows.
file: `bench/CONFIDENCE.md`
> - **The regression-cost denominator.** The "128–2574× cheaper per run" replay claim divides by an LLM re-driving Playwright-MCP (`suite-rre.mjs` hardcodes ~30,249 tok/flow), not by `npx playwright test`. A compiled suite a team already owns re-runs for **zero** tokens, and a live head-to-head (`harness/compiled-suite-vs-replay.mjs`, 4 flows, no LLM either side) showed the compiled suite _faster_ wall-time. Reticle's replay value is consequence oracles + record-by-driving + 0% flake — not token savings against an existing suite. Do not quote the multiple against compiled suites.
limits: 4 flows, one live run; wall-time numbers not given in this doc; table marked "Measured 2026-07-24 and not re-run since".

### 40. finding: A screenshot of the 1280×800 demo costs 1365 image tokens per look versus about 138 (console check) and 250 (network check) text tokens for structured checks, and pixels are blind to 3 of the 8 regressions.
file: `bench/METRIC.md`
> - **Against screenshot/vision agents, the gap is large and now measured (not assumed).** A single screenshot of the demo at the benchmark's 1280×800 viewport = **1365 Anthropic image tokens** (measured artifact, via Anthropic's documented formula `tokens = w·h/750`). By comparison, Reticle's targeted structured observations this version (measured): a console check ≈ **138** tokens, a network check ≈ **250**. So a structured check is **~5–10× cheaper per look** — and, decisively, **pixels are categorically blind to 3 of the 8 regressions** (swallowed 500, console error, hung request are not in the image at all), so no number of screenshots detects them.
file: `bench/METRIC.md`
>   - _Honesty caveat:_ Reticle's per-check figures are the o200k text-token proxy (≈ Anthropic text tokens ±~20%); the 1365 is exact Anthropic image tokens. The comparison is directional, not a single flat "100×". Layer B (now measured for the MCP tools; a screenshot-agent variant remains future) — see agent-loop-and-replay.md.
limits: text tokens are an o200k proxy (±~20%); image tokens from a formula, not an agent run; no screenshot-agent loop was run; 8-scenario demo app.

### 41. finding: On a large non-virtualized grid, a targeted find-act-assert loop cost about 279 tokens versus 3,636 for one full-page snapshot (13×), flat from 800 to 5,000 rows.
file: `bench/SCORECARD.md`
> | **Verify loop on a large DOM** | query → act_and_wait → assert against the success signal, on a non-virtualized N-row grid (`apps/large-dom-bench`) | **~279 tok loop vs a 3,636-tok full snapshot — 13× wedge, flat from 800 to 5,000 rows**; vs a screenshot agent (1,365 image-tok/look × N, blind to the signal) the gap is far larger (`measure-large-dom.mjs`) |
limits: one synthetic large-DOM app; tokens are the o200k proxy; scripted loop, no model in it.

### 42. finding: A whole-page hue-rotate filter changed 21,393 pixels (2.3%) with computed styles unchanged: a screenshot diff caught it, Reticle's always-on computed-style inspect missed it, and only its opt-in CDP visual diff matched the catch.
file: `bench/SCORECARD.md`
> **Measured reverse benchmark** (a loss measured, not asserted): **pixel/paint** — a stray `filter:hue-rotate(90deg) saturate(1.6)` on `html` re-tints the whole rendered page, changing **21,393 pixels (2.3%)** but leaving every computed-style prop Reticle reads (`color`/`backgroundColor`/`opacity`/ geometry) byte-identical. Result: a screenshot-diff **CAUGHT** it (`matched:false`); Reticle's always-on `reticle_inspect` **MISSED** it (signals identical). This is the screenshot's home turf — Playwright catches it natively. Reticle matches the catch **only when DRIVEN**: its opt-in `reticle_visual_diff` (CDP) produced the same `matched:false` verdict. The always-on, no-install SDK is computed-style, not pixels — and that's the honest boundary. (`visual-regression-bench`)
limits: a single constructed regression; no model in the loop.

### 43. finding: Scripted observation pass on 10 injected regressions plus a control: Reticle caught 10 of 10 at 815 tokens per look, Playwright MCP 9 at 1,292, Chrome DevTools MCP 8 at 758 (cheaper because it catches less).
file: `docs/benchmarks.md`
> | **Reticle** | **10 / 10** | **1.00** | **815** | **12.27** |
> | Chrome DevTools MCP | 8 / 10 | 0.82 | 758 | 10.55 |
> | Playwright MCP | 9 / 10 | 0.91 | 1,292 | 6.97 |
file: `docs/benchmarks.md`
> Measured on the observation-cost pass (numbers regenerate from `bench/raw/`). The cross-tool passes last ran on 2026-06-22, against `@playwright/mcp@0.0.76` and `chrome-devtools-mcp@1.3.0`; re-run `pnpm bench:full` before quoting a competitive delta:
limits: no model in the loop (each tool's fixed recipe); demo app; competitor versions since superseded (0.0.79 and 1.7.0) and Reticle moved 0.8.0 to 2.5.0; supersedes the v0.6.10 baseline in bench/METRIC.md where Reticle caught 5/8 behind DevTools' 7/8.

### 44. finding: Observing an authenticated real React dashboard once (snapshot plus network) cost 1,023 tokens with Reticle versus 1,357 for Chrome DevTools MCP and 2,193 for Playwright MCP.
file: `docs/benchmarks.md`
> | **Reticle** | 678 | 345 | **1,023** | ✅ via the app's own `auth:logged-in` signal (**46 tok, un-fakeable**) |
> | Chrome DevTools MCP | 1,105 | 252 | 1,357 | ❌ DOM/network only; can describe, can't verify intent |
> | Playwright MCP | 1,522 | 671 | 2,193 | ❌ DOM/network only |
limits: one app (the vendor's own dashboard), one observation; tokens are the o200k proxy; competitor versions since superseded.

### 45. finding: Source pointers on failures came from the build-time stamp: 83/85 failures carried file:line (79 the exact file) versus 0/22 with stamps stripped, and 0/5 were recoverable by any other route.
file: `bench/CONFIDENCE.md`
> | 3 | A failure names the file to open | 83/85 carry `file:line`; 79 name the exact file | **HIGH** — plus a control (0/22 with stamps stripped) proving the stamp causes it |
> | 4 | That pointer is not obtainable another way | 0/5 recoverable via any other Reticle route, inspect included | **HIGH** — direct measurement, both conditions |
limits: measured 2026-07-24 and not re-run since; one fixture app the authors call well-named; Reticle 0.8.0.

### 46. instance: Dropped advertising every registry tool (48) on the extended MCP surface, capping it at 30 and the default at 18, because editors budget MCP tools by count across servers (Cursor 40); the unmeasured capabilities-tool bet left the default set (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - **The advertised tool surface is capped: 18 tools by default, 30 on `all`.** Editors budget MCP tools as a COUNT shared across every connected server — Cursor allows 40 in total — so advertising 48 from one server can push a user's other servers out or get this one dropped wholesale. Because the budget is a count and not a byte size, trimming parameter prose buys nothing back; only advertising fewer names does.
file: `CHANGELOG.md`
> `reticle_capabilities` leaves the default set: it was added as an explicit bet that orientation replaces exploratory snapshots, its own comment named the measurement that would settle that bet, and that measurement was never run — when the budget turns into a hard count, the unproven entry is the one that gives way.

### 47. finding: Dropped a delegated verification harness reporting only its verdict word; its checks had caught a refund at 1/100th of its amount, fired twice, and a 422, yet the calling agent reported no defect. Each check now carries what decided it (the case to avoid)
file: `CHANGELOG.md`
> Found by running the same merchant-dashboard journey with an agent and with the Harness and comparing every call. The Harness's own checks had caught a refund sent at 1/100th of its amount, fired twice, and a settings save refused with a 422, but its report kept only the verdict word, so the calling agent reported no defect. Each check in the report now carries what decided it: every channel that disagreed, and any write that failed with its response.
limits: none stated (one merchant-dashboard journey)

### 48. finding: Dropped replaying every saved flow first when the harness drives a named persona's journey, because the replays took most of its time on flows unrelated to the journey (the case to avoid)
file: `CHANGELOG.md`
> With a persona, the Harness no longer replays every saved flow first (most of its time, on flows unrelated to the journey), and a replay that stops at a step marked destructive is reported as not run instead of as a regression.
limits: none stated (no timings given)

### 49. finding: Dropped an agent-run `init` turning on network body capture by default; the first drive buffered a workspace's login tokens and customer payloads before anyone chose it. Kept as an opt-in, since `init` runs unattended (the case to avoid)
file: `CHANGELOG.md`
> - **`@reticlehq/server` — `reticle init` no longer turns on network body capture.** It wrote `captureNetworkBodies: true` into the app's `vite.config`, and the first drive after an install therefore buffered every request and response body. Reported by a workspace whose client UI proxies authenticated API traffic through Vite: their login tokens and customer payloads were in the daemon's buffer before anyone had chosen that. The capability is worth having — without a body, a write that answers 2xx grades `outcome_unread`, because a 200 describes the transport and not the result — but that argues for the capability, not for the default. `init` runs unattended, and the person who knows the data is sensitive is not in the room when it does.
limits: none stated (one reporting workspace)

### 50. finding: Dropped a model-driven drive stopping as "goal met" once the page showed the goal's quoted end text; a broken checkout showing "charged $133.60" while charging full price was reported met. The model's finish verdict now decides (the case to avoid)
file: `CHANGELOG.md`
> - **`@reticlehq/server` — a Harness drive no longer calls its goal met because the page shows the goal's end text.** When the page showed the quoted end after a check held, the drive stopped on its own before the model's `finish`. That skipped the platform's last check on the drive's own writes. On a broken checkout the page said "charged $133.60" while the order went out at full price, and the drive reported the goal met. The drive now tells the model to finish and keeps the verdict that finish gives. The step budget bounds a model that does not finish.
limits: none stated (one broken-checkout case)

### 51. finding: Dropped returning an empty changed-file list on any git error in agent-facing tools; a mistyped ref, shallow clone or wrong directory each produced a confident "nothing to re-verify". Failure is now reported; only the CI gate still degrades, explicitly (the case to avoid)
file: `CHANGELOG.md`
> `changedFilesSince` returned `[]` on any git error, and its comment gave the reason: the CLI gate "degrades to 'no changes' and the gate simply passes, never crashes CI". That is right for `reticle gate --since main`. It is wrong for the two MCP tools, where an empty diff is not a degradation but an **answer the agent acts on** — a mistyped ref, a shallow clone with no history, or a daemon outside the repository each produced a confident "nothing to re-verify", in the tools whose entire job is saying what still needs checking.
limits: none stated

### 52. finding: Dropped holding an MCP tool call open for a whole delegated drive; the client's 60-second timeout cut off nearly every drive, leaving no run id, and retries paid twice. It now returns a run id after a bounded wait (the case to avoid)
file: `CHANGELOG.md`
> - **`@reticlehq/server`: a Harness drive no longer has to finish inside one tool call.** `reticle_verify { action: "explore" }` held the call open for the whole drive, so an MCP client's 60-second timeout cut nearly every drive off: the agent got no run id, the daemon kept driving and spending Harness credits, and a retry paid for a second drive. The call now starts the drive, waits up to `wait` seconds (default 45, at most 240) and answers either the full result or `{ status: "running", runId, steps, lastLine }`.
limits: none stated
