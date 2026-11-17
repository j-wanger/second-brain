---
repo: PramodBasavarajMenasi__siftwise
url: https://github.com/PramodBasavarajMenasi/siftwise
commit: 213b83289b61232a3592e3cb7cad27de9df14d25
studied: 2026-11-16
files_read: [README.md, ARCHITECTURE.md, docs/eval-results.md, docs/eval-methodology.md, src/siftwise/mcp/server.py]
---
siftwise is a self-hosted CI test-selection and failure-triage service aimed at agent-driven CI, with an MCP server through which coding agents ask which tests to run and whether a failure is theirs.

## Items

### 1. technique: Every MCP tool result is capped at 8000 characters of JSON: list items are dropped from the end with a "more_<key>" count and truncated flag, then strings are shortened to 200, 80, 30 characters.
file: `src/siftwise/mcp/server.py`
> # Every tool result, as JSON text, stays within this many characters.
> MAX_OUTPUT_CHARS = 8000
> MAX_REASON_CHARS = 200
file: `src/siftwise/mcp/server.py`
>     result["truncated"] = True
>     lists = [k for k, v in result.items() if isinstance(v, list)]
>     while _size(result) > limit and any(result[k] for k in lists):
>         key = max((k for k in lists if result[k]), key=lambda k: _size(result[k]))
>         result[key] = result[key][:-1]
>         more = f"more_{key}"
>         result[more] = int(result.get(more, 0)) + 1
>     for cut in (MAX_REASON_CHARS, 80, 30):

### 2. technique: Agent tools fail open and never crash: any exception becomes a result telling the agent to run the full suite, API calls time out at 30 s to stay under clients' tool-call timeouts (Codex: 60 s), and the token is redacted.
file: `src/siftwise/mcp/server.py`
> # API calls: under the clients' own tool-call timeouts (Codex: 60 s by default), so a
> # hung server still gets the fail-open answer back to the agent.
> TIMEOUT = 30.0
file: `src/siftwise/mcp/server.py`
>     except Exception as exc:  # noqa: BLE001 - an agent tool must answer, not crash
>         result = {"error": f"siftwise failed: {type(exc).__name__}: {exc}"}
>     return _fit(_redact(result, config.token))
file: `src/siftwise/mcp/server.py`
>         "next_step": f"siftwise can't select tests ({problem}): run the full suite",

### 3. technique: Tool results carry an imperative next_step, and triage results are ordered work-first (new_regression, unknown, flaky, pre_existing) so the agent fixes its own regressions and re-runs flakes instead of fixing them.
file: `src/siftwise/mcp/server.py`
> # Work first: what the agent should fix, then what to look at, then what to leave alone.
> VERDICT_ORDER = ("new_regression", "unknown", "flaky", "pre_existing")
file: `src/siftwise/mcp/server.py`
>     if counts.get("flaky"):
>         steps.append(f"re-run the {counts['flaky']} flaky one(s) instead of fixing them")

### 4. technique: Server instructions and tool descriptions state when in the agent's workflow to call each tool ("before running tests", "before trying to fix", "before overriding it"), not only what it does.
file: `src/siftwise/mcp/server.py`
> siftwise knows this repository's test history. Before running tests after a change, call
> select_tests and run the command it returns instead of the full suite. When tests fail, call
> triage_failure before trying to fix anything: fix new_regression failures; flaky ones need a
> re-run, not a fix; pre_existing ones were already failing on main. Use explain when a
> selection or a verdict surprises you.

### 5. technique: Tool schemas are kept plain (each parameter described, optional ones as plain JSON types, no anyOf with null) because some MCP clients' schema converters mishandle them.
file: `src/siftwise/mcp/server.py`
> Schemas are kept plain for every client: each parameter has a description, and optional ones
> are plain JSON types (no ``anyOf`` with null), which some clients' converters mishandle.

### 6. idea: Evaluate a predictor by replaying history with "no peeking": use only data strictly before each cut-off, so the replayed answer equals what it would have said live.
file: `ARCHITECTURE.md`
> - **No peeking.** Triage, the replay evals and shadow verdicts use only runs strictly before
>   the cut-off (by run time, then id), and never another upload of the same CI run attempt; the
>   one exception is the attempt's own re-runs, for rule 1. A test's file path counts only if it
>   was reported before the cut-off. `test_stats` (which includes later runs) is never used in
>   triage. Triaging an old run gives the answer it would have got live.

### 7. idea: When a system has a safe fallback, report metrics on the cases where it did not fall back, because the fallback catches everything and the all-cases figure flatters it; and say "unknown" rather than guess.
file: `docs/eval-methodology.md`
> - **Selective-only figures** count only runs where siftwise didn't fall back to the full
>   suite: a fallback catches everything, so the all-runs figure flatters the selector.
file: `ARCHITECTURE.md`
> - `unknown` always has low confidence. Triage never guesses.

### 8. finding: Triage on substrate: new_regression precision 319/319, pre_existing 2,092/2,092, regression recall 319/406 (78.6%), 5 regressions called flaky; 456 of 3,620 failures (12.6%) got unknown.
file: `docs/eval-results.md`
> | Precision of `new_regression` | 319 / 319 (high 177/177, medium 141/141) |
> | Precision of `pre_existing` | 2,092 / 2,092 (high 1,333/1,333, **medium 759/759**) |
> | Precision of `flaky` | 678 / 683, but see below |
> | Regressions called flaky | **5** (below) |
> | Regressions found (recall) | 319 / 406 (78.6%): 62 `unknown` not linked to the change, 20 `unknown` linked but known flaky ("re-run to tell"), 5 `flaky` |
> | `unknown` over all failures | 456 / 3,620 (12.6%): 347 in 22 runs with an unknown diff |
file: `docs/eval-results.md`
> - **The labels are proxies.** Label (a) uses the selector's links on a later diff, the same
>   mapping verdict rule 6 uses, so `new_regression` precision is partly measured with the
>   engine's own links; on rdflib that check is nearly always "linked".
limits: proxy labels partly built from the engine's own links; flaky precision is mostly by construction (678 of 683 from the same rule as the label); substrate has 8 days of history; episodes are few (12 on rdflib, 34 on substrate, one of them 332 of the 406 regressions); the 5 regressions called flaky are judged probable label noise by the authors.

### 9. finding: Replaying rdflib CI, selection caught 2,049 of 2,050 failures (140 of 141 in runs that went selective), but because nearly every module reaches nearly every test, estimated time skipped was only 0.2–0.6%.
file: `docs/eval-results.md`
> - **Final: 2,049 of 2,050 failures caught** in the 39 failing PR runs, 140 of 141 in the 18
>   runs that went selective, plus 1 of 1 in the main replay. The one miss is
>   `test_service_with_bound_solutions`, a remote-service test that also failed in 2 earlier
>   unrelated runs: flaky, for week-4 flaky detection to handle.
file: `docs/eval-results.md`
>   test time. Estimated time skipped across all runs fell from 10–19% (round 1, with misses)
>   to 0.2–0.6%.
limits: one repo's past CI (39 failing PR runs); failures cluster, one bad change can fail many tests; time skipped is estimated from historical average durations; no live shadow-mode numbers published yet.
