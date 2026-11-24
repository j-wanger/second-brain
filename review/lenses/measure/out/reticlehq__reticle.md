---
repo: reticlehq__reticle
lens: measure
docs_read: [bench/agent-loop-and-replay.md, bench/CONFIDENCE.md, bench/honesty/results.md, bench/METRIC.md, bench/SCORECARD.md, docs/benchmarks.md]
---
## Items

### finding: Isolating description trimming: with the same 12 curated tools, first-sentence descriptions cut tool-definition cost 7.2k to 6.1k tok/turn and moved gpt-4o from 69,956 tokens at 4/5 to 54,930 at 5/5.
file: `bench/agent-loop-and-replay.md`
> The lean `core` def cost is **schema-dominated** (~5.6k of 7.2k tok/turn is the input schemas; only ~1.3k is descriptions). Stripping schema field-descriptions would save ~1.6k but removes the param/enum guidance that helped the agent reach the right call — too risky. So the safe lever: advertise only the **first sentence** of each tool description on lean profiles (purpose only; param-level schema guidance kept intact). `core` def cost: 7.2k → **6.1k tok/turn**.
file: `bench/agent-loop-and-replay.md`
> | core, desc-trim                              | 12    | 69,956      | 4              |
> | core, terse desc                             | 12    | 54,930      | 5              |
> | **core, terse desc + schema-trim (shipped)** | 12    | **46,540**  | 4              |
file: `bench/agent-loop-and-replay.md`
> **Caveat:** single 5-cell runs are noisy (±1 verdict). Tight numbers need multi-run averaging; the direction (full → lean halves tokens and lifts accuracy; below-12-tools regresses) is robust. Shipped: `core` = the 12-tool lean profile; lean profiles advertise terse tool + parameter descriptions. Agents should run `RETICLE_TOOL_PROFILE=core`.
limits: one model (gpt-4o), 5 scenarios, max 14 turns, single runs; authors say runs are noisy by ±1 verdict and attribute the 5-vs-4 swing after schema-trim to run-to-run variance; historical record with retired profile names.

### finding: Adding two on-demand meta-tools to the 12-tool hot set (hybrid) made gpt-4o worse and costlier: 3/5 at 61,836 tokens versus 5/5 at 54,930 for the 12 tools alone.
file: `bench/agent-loop-and-replay.md`
> | core terse (12)       | 5,638         | **5**          | 54,930            |
file: `bench/agent-loop-and-replay.md`
> | **hybrid (12 + 2)**   | ~5,900        | 3              | 61,836            |
file: `bench/agent-loop-and-replay.md`
> **The mechanism works; the accuracy does not — with a model that isn't built for it.** Pure `dynamic` is by far the cheapest per-turn surface, but gpt-4o **bails** (gives a premature verdict in 2 turns without verifying — hidden-api-500) or **flails** (12–14 turns rediscovering tools, then misses — console-error, missing-modal), landing at **2/5**. `hybrid` is the worst of both: the meta-tools tempt the model to explore (more turns) on top of core's def cost → **3/5 @ 62k**.
limits: gpt-4o in a naive OpenAI chat-completions loop with no discovery scaffolding; 5 scenarios, single runs (±1 verdict noise); authors expect on-demand loading to do better in a client built for it (e.g. Claude Code); profile names now retired.

### finding: Suite replay verdict cost was re-measured after the verdict began naming contradictions and unreached routes: 47 tok became 365 tok at K=2 and 483 at K=4, so the advantage over LLM re-drive fell from 2574× to 251×.
file: `bench/SCORECARD.md`
> | Suite verify, K=2 | 47 tok (1287×) | 68 tok (890×) | **365 tok (166×)** | the verdict now names unreached routes, contradictions and shared-session isolation |
> | Suite verify, K=4 | 47 tok (2574×) | 68 tok (1779×) | **483 tok (251×)** | same; about 60 tok per added flow, so **sub-linear in K**, not constant |
file: `bench/SCORECARD.md`
> **Quote the 2026-10-06 column.** Read-cost is no longer flat in K: the verdict now reports per-flow contradictions and what the suite never reached, which is what makes it worth reading, and it costs about 60 tokens a flow. Against re-driving each flow with an LLM (~30k a flow) the ratio still grows with suite size, but it is 251× at four flows, not 1779× or 2574×.
limits: K=2 and K=4 flows only; the denominator is an LLM re-drive (~30k tokens a flow, a hardcoded figure), not a compiled Playwright suite; the 47-token and 68-token figures are superseded by the 2026-10-06 column.

### finding: Against a compiled Playwright suite rather than an LLM re-drive, deterministic replay has no token advantage (the suite re-runs for zero tokens) and the compiled suite was faster in wall time on 4 flows.
file: `bench/CONFIDENCE.md`
> - **The regression-cost denominator.** The "128–2574× cheaper per run" replay claim divides by an LLM re-driving Playwright-MCP (`suite-rre.mjs` hardcodes ~30,249 tok/flow), not by `npx playwright test`. A compiled suite a team already owns re-runs for **zero** tokens, and a live head-to-head (`harness/compiled-suite-vs-replay.mjs`, 4 flows, no LLM either side) showed the compiled suite _faster_ wall-time. Reticle's replay value is consequence oracles + record-by-driving + 0% flake — not token savings against an existing suite. Do not quote the multiple against compiled suites.
limits: 4 flows, one live run; wall-time numbers not given in this doc; table marked "Measured 2026-07-24 and not re-run since".

### finding: A screenshot of the 1280×800 demo costs 1365 image tokens per look versus about 138 (console check) and 250 (network check) text tokens for structured checks, and pixels are blind to 3 of the 8 regressions.
file: `bench/METRIC.md`
> - **Against screenshot/vision agents, the gap is large and now measured (not assumed).** A single screenshot of the demo at the benchmark's 1280×800 viewport = **1365 Anthropic image tokens** (measured artifact, via Anthropic's documented formula `tokens = w·h/750`). By comparison, Reticle's targeted structured observations this version (measured): a console check ≈ **138** tokens, a network check ≈ **250**. So a structured check is **~5–10× cheaper per look** — and, decisively, **pixels are categorically blind to 3 of the 8 regressions** (swallowed 500, console error, hung request are not in the image at all), so no number of screenshots detects them.
file: `bench/METRIC.md`
>   - _Honesty caveat:_ Reticle's per-check figures are the o200k text-token proxy (≈ Anthropic text tokens ±~20%); the 1365 is exact Anthropic image tokens. The comparison is directional, not a single flat "100×". Layer B (now measured for the MCP tools; a screenshot-agent variant remains future) — see agent-loop-and-replay.md.
limits: text tokens are an o200k proxy (±~20%); image tokens from a formula, not an agent run; no screenshot-agent loop was run; 8-scenario demo app.

### finding: On a large non-virtualized grid, a targeted find-act-assert loop cost about 279 tokens versus 3,636 for one full-page snapshot (13×), flat from 800 to 5,000 rows.
file: `bench/SCORECARD.md`
> | **Verify loop on a large DOM** | query → act_and_wait → assert against the success signal, on a non-virtualized N-row grid (`apps/large-dom-bench`) | **~279 tok loop vs a 3,636-tok full snapshot — 13× wedge, flat from 800 to 5,000 rows**; vs a screenshot agent (1,365 image-tok/look × N, blind to the signal) the gap is far larger (`measure-large-dom.mjs`) |
limits: one synthetic large-DOM app; tokens are the o200k proxy; scripted loop, no model in it.

### finding: A whole-page hue-rotate filter changed 21,393 pixels (2.3%) with computed styles unchanged: a screenshot diff caught it, Reticle's always-on computed-style inspect missed it, and only its opt-in CDP visual diff matched the catch.
file: `bench/SCORECARD.md`
> **Measured reverse benchmark** (a loss measured, not asserted): **pixel/paint** — a stray `filter:hue-rotate(90deg) saturate(1.6)` on `html` re-tints the whole rendered page, changing **21,393 pixels (2.3%)** but leaving every computed-style prop Reticle reads (`color`/`backgroundColor`/`opacity`/ geometry) byte-identical. Result: a screenshot-diff **CAUGHT** it (`matched:false`); Reticle's always-on `reticle_inspect` **MISSED** it (signals identical). This is the screenshot's home turf — Playwright catches it natively. Reticle matches the catch **only when DRIVEN**: its opt-in `reticle_visual_diff` (CDP) produced the same `matched:false` verdict. The always-on, no-install SDK is computed-style, not pixels — and that's the honest boundary. (`visual-regression-bench`)
limits: a single constructed regression; no model in the loop.

### finding: Scripted observation pass on 10 injected regressions plus a control: Reticle caught 10 of 10 at 815 tokens per look, Playwright MCP 9 at 1,292, Chrome DevTools MCP 8 at 758 (cheaper because it catches less).
file: `docs/benchmarks.md`
> | **Reticle** | **10 / 10** | **1.00** | **815** | **12.27** |
> | Chrome DevTools MCP | 8 / 10 | 0.82 | 758 | 10.55 |
> | Playwright MCP | 9 / 10 | 0.91 | 1,292 | 6.97 |
file: `docs/benchmarks.md`
> Measured on the observation-cost pass (numbers regenerate from `bench/raw/`). The cross-tool passes last ran on 2026-06-22, against `@playwright/mcp@0.0.76` and `chrome-devtools-mcp@1.3.0`; re-run `pnpm bench:full` before quoting a competitive delta:
limits: no model in the loop (each tool's fixed recipe); demo app; competitor versions since superseded (0.0.79 and 1.7.0) and Reticle moved 0.8.0 to 2.5.0; supersedes the v0.6.10 baseline in bench/METRIC.md where Reticle caught 5/8 behind DevTools' 7/8.

### finding: Observing an authenticated real React dashboard once (snapshot plus network) cost 1,023 tokens with Reticle versus 1,357 for Chrome DevTools MCP and 2,193 for Playwright MCP.
file: `docs/benchmarks.md`
> | **Reticle** | 678 | 345 | **1,023** | ✅ via the app's own `auth:logged-in` signal (**46 tok, un-fakeable**) |
> | Chrome DevTools MCP | 1,105 | 252 | 1,357 | ❌ DOM/network only; can describe, can't verify intent |
> | Playwright MCP | 1,522 | 671 | 2,193 | ❌ DOM/network only |
limits: one app (the vendor's own dashboard), one observation; tokens are the o200k proxy; competitor versions since superseded.

### finding: Source pointers on failures came from the build-time stamp: 83/85 failures carried file:line (79 the exact file) versus 0/22 with stamps stripped, and 0/5 were recoverable by any other route.
file: `bench/CONFIDENCE.md`
> | 3 | A failure names the file to open | 83/85 carry `file:line`; 79 name the exact file | **HIGH** — plus a control (0/22 with stamps stripped) proving the stamp causes it |
> | 4 | That pointer is not obtainable another way | 0/5 recoverable via any other Reticle route, inspect included | **HIGH** — direct measurement, both conditions |
limits: measured 2026-07-24 and not re-run since; one fixture app the authors call well-named; Reticle 0.8.0.
