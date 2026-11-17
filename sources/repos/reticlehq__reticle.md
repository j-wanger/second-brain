---
repo: reticlehq__reticle
url: https://github.com/reticlehq/reticle
commit: 401d915d2de3eaef53a07c45d7e16b5cae5d6050
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/token-efficiency.md, docs/prompt-capture.md, bench/FALSE-GREEN-SCORECARD.md, bench/METRIC.md, bench/agent-loop-and-replay.md, scripts/check-lossy-transforms.mjs, server/src/surface/tools/tool-surface.ts, server/src/surface/tools/read/snapshot-delta.ts, server/src/portal/session/output-budget.ts]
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
