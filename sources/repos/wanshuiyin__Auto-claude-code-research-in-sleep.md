---
repo: wanshuiyin__Auto-claude-code-research-in-sleep
url: https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep
commit: 8f3110718259d9b804e2a71e8edc0e7887ddeac4
studied: 2026-11-16
files_read: [README.md, AGENT_GUIDE.md, agents/aris-fanout-leaf.md, skills/shared-references/reviewer-independence.md, skills/shared-references/fan-out-pattern.md, skills/shared-references/acceptance-gate.md, skills/shared-references/resumable-runs.md, skills/shared-references/experiment-integrity.md, skills/shared-references/capture-antipatterns.md, skills/shared-references/injection-hygiene.md, skills/auto-review-loop/SKILL.md, skills/meta-optimize/SKILL.md, tools/review_gate.py, tools/run_state.py, tools/threat_scan.py, tools/capture_filter.py]
---
ARIS is a Markdown skill pack (plus Python helpers and MCP bridges) for autonomous ML research loops in Claude Code/Codex and similar hosts, built around one executor model and a reviewer from a different model family.

## Items

### 1. idea: Self-review by the same model gets stuck in correlated blind spots; route review to a different model family, and two models capture most of the gain.
file: `README.md`
> > 💭 **Why not self-play with a single model?** Using Claude Code subagents or agent teams for both execution and review is technically possible, but tends to fall into **local minima** — the same model reviewing its own patterns creates blind spots.
file: `README.md`
> > 💭 **Why two models, not more?** Two is the minimum needed to break self-play blind spots, and 2-player games converge to Nash equilibrium far more efficiently than n-player ones. Adding more reviewers increases API cost and coordination overhead with diminishing returns — the biggest gain is going from 1→2, not 2→4.

### 2. technique: The review loop's stop decision is code, not prose: it derives model families from executor and reviewer identities and refuses to stop on a same-family or underivable-family verdict.
file: `tools/review_gate.py`
> The skill remains the orchestrator.  This helper owns only the stop/continue/
> escalate decision so that the safety-critical transition table is executable
> and testable instead of existing solely as prose in SKILL.md.
file: `tools/review_gate.py`
>         if executor == reviewer:
>             return Transition(
>                 "review_unavailable",
>                 None,
>                 False,
>                 "failed",
>                 "HTTP reviewer is same-family as the declared executor model",
>             )

### 3. idea: Pass the reviewer file paths and the review task, never the executor's summary, interpretation, prior-round critique or list of fixes; pre-digested input makes the reviewer judge the executor's framing.
file: `skills/shared-references/reviewer-independence.md`
> **Content must reach the reviewer unfiltered. The executor points to files and sets the review task; the reviewer reads and judges independently.**
file: `skills/shared-references/reviewer-independence.md`
> - ❌ Executor's summary or paraphrase of file contents
file: `skills/shared-references/reviewer-independence.md`
> - ❌ Executor's description of what was changed since last round (e.g., "I fixed X, Y, Z")

### 4. idea: A loop may drive itself but not acquit itself: objective gates (exit code, file exists, counter hit) may be self-judged; merit gates (good, valid, novel) need a different model family or a deterministic verifier.
file: `skills/shared-references/acceptance-gate.md`
> > **A goal/loop can DRIVE; it cannot ACQUIT.**
file: `skills/shared-references/acceptance-gate.md`
> A gate is Type-A iff a non-LLM process (a shell exit code, a stat on the
> filesystem, a counter, a parser reading a benchmark's own output) could
> in principle answer it with the same answer Claude gives.

### 5. technique: Run state splits executor `done` from reviewer `accepted`; `accept` requires a verdict id and reviewer, and resume goes to the first phase not accepted/skipped, so a done-but-unreviewed phase is re-validated.
file: `tools/run_state.py`
>     if not verdict_id or not reviewer:
>         raise ValueError("accept requires a non-empty verdict_id AND reviewer — "
>                          "a phase cannot be accepted without recording who acquitted it.")
file: `tools/run_state.py`
>     A `done`-but-not-`accepted` phase IS a resume target: its cross-model audit is
>     still owed and must run before the next phase proceeds.
file: `skills/shared-references/resumable-runs.md`
> **Resume walks forward to the first phase that is NOT terminal ({`accepted`, `skipped`})** — never

### 6. technique: Fan-out subagents generate but never score: a leaf agent with only Read/Grep/Glob and maxTurns 8, at most 8 shards and 4 concurrent, no recursion, and a coverage receipt of planned vs covered units.
file: `agents/aris-fanout-leaf.md`
> tools: Read, Grep, Glob
> model: inherit
> maxTurns: 8
file: `skills/shared-references/fan-out-pattern.md`
> ARIS_FANOUT_MAX_SHARDS: 8
> ARIS_FANOUT_MAX_CONCURRENCY: 4
> ARIS_FANOUT_SHARD_MAX_TURNS: 8
> ARIS_FANOUT_ALLOW_RECURSION: false
> ARIS_FANOUT_REQUIRE_COVERAGE_RECEIPT: true

### 7. technique: Memory and re-injected content are regex-scanned; a hit replaces the entry in context with a visible [BLOCKED] placeholder naming pattern ids while the raw text stays on disk for a human, and a clean scan is not treated as safe.
file: `tools/threat_scan.py`
>     placeholder = (
>         f"[BLOCKED: {label} matched threat pattern(s): {', '.join(findings)} "
>         f"— raw text preserved on disk; review and remove. Not injected into context.]"
>     )
file: `skills/shared-references/injection-hygiene.md`
> A clean layer-1 scan means only *"no known-bad strings"*, never *"safe"*. This

### 8. technique: A deterministic capture filter keeps operational noise (raw errors, transient 429/OOM, "tool X can't do Y") out of durable memory, because negative tool-capability claims harden into self-cited refusals.
file: `skills/shared-references/capture-antipatterns.md`
> The cardinal rule: **store *how to fix* / *what config is missing* / *the
> workaround*, never *"X can't do Y"*.** A negative capability claim about your own
> tooling is the most dangerous capture — it gets loaded into every future session
> and the agent cites it against itself long after the real cause is gone.
file: `tools/capture_filter.py`
>     (re.compile(r"\b(rate limit|429|quota exceeded|503|502|temporarily unavailable)\b", re.I), "transient_error"),
>     (re.compile(r"\bCUDA out of memory\b|\bOOM\b", re.I), "transient_error"),

### 9. finding: One overnight 4-round auto-review run raised the AI reviewer's score from 5.0/10 to 7.5/10 while running 20+ GPU experiments; a seed study killed the main improvement claim along the way.
file: `README.md`
> A real overnight 4-round run on an ML research project — the AI reviewer's score climbed **5.0/10 (borderline reject) → 7.5/10 (review-ready)** as the loop autonomously ran **20+ GPU experiments**, rewrote the narrative framing, and killed claims that didn't hold up, all without human intervention.
file: `README.md`
> | Round 3 | 7.0/10 | Large seed study killed main improvement claim |
file: `README.md`
> Real projects that used the full ARIS pipeline end-to-end. **The scores listed are AI-review signals ([CSPaper](https://cspaper.org/) / [Stanford Agentic Reviewer](https://paperreview.ai/)), not venue acceptances** — and since ARIS optimizes *through* AI-review loops, high AI scores are an expected byproduct, not proof of acceptance (human reviewers still bring literature / venue / community judgment an AI reviewer misses).
limits: single run on one project; score is from an AI reviewer, and the authors note that loops optimizing through AI review make high AI scores an expected byproduct, not proof of acceptance; reviewer model not stated for this run.

### 10. instance: Long review loops persist round state to a JSON file each round so they can resume after context compaction, with an append-only acquittal log alongside (unmeasured).
file: `skills/auto-review-loop/SKILL.md`
> Long-running loops may hit the context window limit, triggering automatic compaction. To survive this, persist state to `review-stage/REVIEW_STATE.json` after each round:

### 11. instance: Self-improvement is split into a read-only proposer (no Write/Edit tool, stages patches) and a separate human-invoked applier, so the loop cannot land its own skill patch (unmeasured).
file: `skills/meta-optimize/SKILL.md`
> meta-optimize **proposes**; it does not **land**. The mutation of the skill corpus
> is the exclusive job of a separate, human-invoked skill: [`/meta-apply`](../meta-apply/SKILL.md).
