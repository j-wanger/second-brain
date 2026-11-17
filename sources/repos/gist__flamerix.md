---
repo: gist__flamerix
url: https://github.com/j-wanger/na-na-research.git
commit: 7f6ffb015718eef75c5dde3d38a4c5c5e7bf2cd3
studied: 2026-11-16
files_read: [README.md, no-agent-summary.js.txt]
---
A gist (README plus a ~70-line Bun preload script) that measures and switches off a hidden background side-query in a coding-agent CLI: a periodic call that re-sends each background agent's full transcript to the model to write a 3-5 word status line.

## Items

### 1. finding: A background status-line summarizer side-query cost 16.4 % of all agent-CLI spend (main conversation 15.7 %) and 19.7 % of API requests; 96 % of it ran on Opus at ≈ 9,000 input tokens per output token; 0 % after disabling.
file: `README.md`
> | `query_source = agent_summary` | week before the hook | 2 days after |
> |---|---|---|
> | share of all Claude Code spend | **16.4 %** (main conversation: 15.7 %) | **0 %** |
> | share of all API requests | **19.7 %**, about 1 in 5 | **0 %** |
> | part of that spend on Opus | 96 % | — |
> | input tokens per output token | ≈ 9,000 : 1 | — |
file: `README.md`
> Spend here means Claude Code's own per-request estimate (`cost_usd`), not an invoice: on a
> subscription, what you lose is rate-limit headroom. We are not the only ones who measured it:
> [#86879](https://github.com/anthropics/claude-code/issues/86879) collects four independent
> measurements of 18–26 %.
limits: one organisation's own OpenTelemetry data, one week before vs 2 days after; spend is the client's per-request cost estimate, not an invoice; four other independent measurements cited at 18–26 %.

### 2. finding: The side-query's weekly share of spend grew from 3.5–7 % in July to 7.3 % then 11.8 % after a version update, and to about 16 % by mid-October, as the feature moved from opt-in to on by default.
file: `README.md`
> In our telemetry its weekly share of spend went from 3.5–7 % in July (the fork gate was already
> open for us) to 7.3 % and then 11.8 % in the week we picked up 2.1.233, and to about 16 % by
> mid-October.
limits: one organisation's telemetry; no sample size or variance stated.

### 3. finding: Prompt caching made the transcript-replay summary cheaper but not cheap: about 98 % of calls re-read from cache, and the ~2 % with a cold cache carried over a third of its cost.
file: `README.md`
> - **The prompt cache makes it cheaper, not cheap.** About 98 % of these calls re-read the
>   transcript from cache; the ~2 % that hit a cold cache carry over a third of the summary's cost.
limits: none stated

### 4. idea: Hidden side-queries (summaries, status lines) can cost as much as the main conversation and are invisible to cost tools that read transcripts; attribute spend per query source from request-level telemetry to find them.
file: `README.md`
> The anomaly was detected by [DRIM](https://flamerix.ai) in Claude Code's OpenTelemetry export:
> grouping `claude_code.api_request` events by `query_source` showed `agent_summary` costing **more than the main conversation itself**.
file: `README.md`
> - **Cost tools that read transcripts don't see it.** These requests are not written to the
>   session logs on disk ([#104358](https://github.com/anthropics/claude-code/issues/104358)); only
>   the OpenTelemetry export shows them.

### 5. finding: Live A/B test per version (one subagent, 8 steps of ~20 s, ~2.5-min run) counted summary forks as no hook / hook in `pass` (control) / hook `off`: 5 / 5 / 0 on most versions tested from 2.1.301 to 2.1.317.
file: `README.md`
> **Live:** `claude -p --model haiku` with
> `CLAUDE_CODE_AGENT_PROGRESS_SUMMARIES=1` (headless runs don't arm the summary timer without it),
> one subagent doing 8 steps of ~20 s, counting `[AgentSummary] Forking` in `--debug-file`.
file: `README.md`
> | version | published | sha256 | static | summary forks in a ~2.5-min agent run: no hook / hook `pass` / hook `off` | notes |
file: `README.md`
> | 2.1.317 **v4** | 2026-11-02 | `eb224419e344` | OK | **5 / 5 / 0** | `latest` on 2026-11-03 |
file: `README.md`
> | 2.1.301 | 2026-10-15 | `bc1aad9982c7` | OK | **5 / 5 / 0** | same with earlier hook builds; interactive `off` also 0 |
file: `README.md`
> 5 / 5 / 0 = the fork happens on this version, merely loading the hook changes nothing, and `off`
> removes it.
limits: one run per version, model haiku, headless with an opt-in env var; some rows show 5 / 6 / 0 because a loaded machine or an extra agent step let one more 30 s tick fit; older versions 2.1.257 and 2.1.280 gave 1 / 1 / 0; other platforms reported by third parties, some with a derivative hook.

### 6. technique: A pass-through `pass` mode loads and logs the hook but arms every timer untouched, giving an A/B control that separates the effect of loading the hook from the effect of suppressing the call.
file: `no-agent-summary.js.txt`
> const RAW_MODE = process.env.CC_AGENT_SUMMARY_MODE || "off";
> const MODE = RAW_MODE === "pass" ? "pass" : "off";
file: `README.md`
> | `CC_AGENT_SUMMARY_MODE` | `off` (default), `pass` | `off` suppresses the summary timer. `pass` is the A/B control: loads and logs, arms every timer untouched. Any other value warns on stderr and acts as `off`. |

### 7. technique: Disable one background model call in a closed, bytecode-compiled agent by wrapping the global setTimeout, matching the callback's source text against anchor strings, and returning an inert 2^31−1 ms handle instead.
file: `no-agent-summary.js.txt`
> const ANCHORS = ["[AgentSummary] Timer fired", "agent_summary"];
file: `no-agent-summary.js.txt`
> const src = Function.prototype.toString.call(fn);
> v = ANCHORS.some((a) => src.includes(a));
file: `no-agent-summary.js.txt`
> const t = orig(() => {}, 2 ** 31 - 1); // clearTimeout-compatible handle, never fires

### 8. instance: The authors document that matching by source text fails open silently after an update, so the only reliable check is that the per-source request count stays at zero in telemetry. (unmeasured)
file: `README.md`
> Matching is by **source text**: an anchor must sit inside the callback passed to the timer. If an
> update breaks that, the hook matches nothing and summaries silently come back.
file: `README.md`
> If you export OpenTelemetry, `query_source = agent_summary` should stay at zero; this
>    is the only check that catches every failure mode.
