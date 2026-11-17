---
repo: wanshuiyin__Auto-claude-code-research-in-sleep
url: https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep
commit: 8f3110718259d9b804e2a71e8edc0e7887ddeac4
studied: 2026-11-16
files_read: [README.md, AGENT_GUIDE.md, agents/aris-fanout-leaf.md, skills/shared-references/reviewer-independence.md, skills/shared-references/fan-out-pattern.md, skills/shared-references/acceptance-gate.md, skills/shared-references/resumable-runs.md, skills/shared-references/experiment-integrity.md, skills/shared-references/capture-antipatterns.md, skills/shared-references/injection-hygiene.md, skills/auto-review-loop/SKILL.md, skills/meta-optimize/SKILL.md, tools/review_gate.py, tools/run_state.py, tools/threat_scan.py, tools/capture_filter.py, skills/shared-references/effort-contract.md, skills/shared-references/assurance-contract.md, skills/shared-references/evidence-precheck.md, skills/shared-references/review-scope-limits.md, skills/shared-references/skill-governance.md, skills/shared-references/taste-calibration.md, skills/shared-references/output-manifest.md, skills/shared-references/external-cadence.md, skills/shared-references/output-composition.md, skills/shared-references/reviewer-routing.md, skills/shared-references/review-tracing.md, skills/shared-references/integration-contract.md, skills/shared-references/citation-discipline.md, tools/evidence_check.py, tools/verify_paper_audits.sh, tools/provenance.py, tools/iteration_log.py, tools/forensics_gate.py, tools/idea_discovery_gate.py, tools/check_skills_inventory.py, tools/skill_picker.py, tools/meta_opt/check_ready.sh, tools/meta_opt/log_event.sh, tools/meta_opt/trigger_eval.py, tools/meta_opt/trigger_evals.sample.json, templates/claude-hooks/corpus_write_guard.json, templates/claude-hooks/corpus_write_guard.py, templates/claude-hooks/meta_logging.json, docs/SESSION_RECOVERY_GUIDE.md, docs/CODEX_POLICY_AUDIT.md, skills/kill-argument/SKILL.md, skills/experiment-audit/SKILL.md]
deepened: 2026-11-16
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

### 12. idea: Keep "how much work" (effort: depth, rounds, tokens) and "how strict" (assurance: whether audits may silently skip) as separate axes; conflating them let a max-effort run skip all three submission audits.
file: `skills/shared-references/assurance-contract.md`
> Historically `effort` (lite/balanced/max/beast) was conflated with audit strictness.
> The result: `effort: beast` did not guarantee mandatory audits ran — phases were
> gated by content detectors (e.g. `if \begin{theorem} exists`) and could silently
> skip. A user reported `effort: beast` produced a "draft-quality" paper with all
> three submission-gate audits skipped.
file: `skills/shared-references/effort-contract.md`
> | Codex reasoning_effort | **≥ xhigh** (deep-audit skills run `ultra` — tier table in `reviewer-routing.md`) | Reviewer quality is non-negotiable. `effort` never moves the reviewer tier in either direction — and ARIS `— effort: max` is NOT Codex `model_reasoning_effort: max` (different axes: pipeline workload vs reviewer reasoning depth) |

### 13. technique: Every mandatory audit writes a verdict artifact (one of 6 values, never a silent skip) with SHA256 of each input; an external verifier rehashes inputs and fails on STALE, so edits after an audit invalidate it.
file: `skills/shared-references/assurance-contract.md`
> A silent skip leaves no record. There's no way to distinguish "we checked and
> there was nothing" from "we forgot." This contract makes that distinction
> mandatory.
file: `tools/verify_paper_audits.sh`
> #   1  Any blocking issue (missing artifact / schema invalid / STALE / FAIL /
> #      BLOCKED / ERROR at submission level)
file: `tools/verify_paper_audits.sh`
> ALLOWED_VERDICTS=("PASS" "WARN" "FAIL" "NOT_APPLICABLE" "BLOCKED" "ERROR")

### 14. technique: A deterministic, no-model pre-check runs before the cross-model jury: each claim's cited (value, source) is checked for file existence and exact numeric-token match; it is tuned to never emit a false `verified`.
file: `tools/evidence_check.py`
>     stage 1 (this file)  deterministic. Catches HALLUCINATION — the cited path
>                          is missing, or the cited value is not in the source.
>                          Cheap, no model, fail-closed (favors false-negative).
>     stage 2 (the jury)   cross-model (codex/gemini). Catches WRONG-BUT-REAL — the
>                          number IS in the file, but it doesn't support the claim.
file: `skills/shared-references/evidence-precheck.md`
> matches `73.20` but `73` does NOT match `73.5`); a non-numeric value by

### 15. finding: Over one day of maintenance review (~10 rounds of one reviewer model), every discarded proposal was over-defense (hash binding, extra lint, compat layer, ms race); the same reviewer found five real shipped defects, so prompts now bound what it may propose, not what it looks for.
file: `skills/shared-references/review-scope-limits.md`
> Not a style preference. Measured over one day of real maintenance review
> (2026-08-10, ~10 rounds of gpt-6-astra at xhigh/ultra), every discarded proposal
> fell in these categories: adding hash binding to a gate that already had four
> layers, adding a lint to mechanize a rule the corpus deliberately keeps as prose,
> adding a dual-spelling compatibility layer for what was a typo, and hardening a
> race that closes in milliseconds. None was self-limiting; each had to be refused
> by hand.
file: `skills/shared-references/review-scope-limits.md`
> The same reviewer, in the same rounds, found five genuine defects that had shipped
> — including one that killed every job in the experiment queue at 60 seconds. The
> reviewer is worth its cost. This contract is how that value arrives without the
> tax.
limits: one day, ~10 rounds, one reviewer model (gpt-6-astra at xhigh/ultra) on one repo; counts of discarded proposals not given.

### 16. technique: Provenance as authorization: automation may rewrite only artifacts with a sidecar marking them machine-authored, and writing that stamp raises if author and reviewer are the same model family or either family is unknown.
file: `tools/provenance.py`
>     """True iff the artifact has a provenance record marking it machine-authored.
>     Auto-curation (meta-optimize etc.) may ONLY touch artifacts where this is True —
>     canonical hand-written skills and user notes have no such record and are off-limits."""
file: `tools/provenance.py`
>     if fa == "unknown" or fr == "unknown":
>         raise ValueError(

### 17. idea: Subjective quality can be graded only after writing taste down: 2-7 weighted axes, calibrated first on 3 human-curated good and 3 bad exemplars the executor never picks; unanchored scores must say `calibration: none`.
file: `skills/shared-references/taste-calibration.md`
> The grader first scores **3 known-good and 3 known-bad reference exemplars** on
> the same axes, so the scale is anchored to concrete artifacts instead of the
> grader's free-floating prior.
file: `skills/shared-references/taste-calibration.md`
> Define 2–7 named axes and give each an explicit weight; weights sum to 1.0.
file: `skills/shared-references/taste-calibration.md`
> - Sanity check: if the calibrated scores don't separate the sets (a "bad"
>   exemplar scores at or above a "good" one on the composite), the rubric is
>   broken — fix the rubric before trusting any target score.

### 18. idea: Schedule the wait, never the verdict: timers fit waits on the outside world (job done, GPU free); wrapping a verdict loop in a timer adds no signal, starts a fresh reviewer thread each tick and loses its memory of prior critique.
file: `skills/shared-references/external-cadence.md`
> One-liner: **schedule the wait, never the verdict.**
file: `skills/shared-references/external-cadence.md`
>   the skill from the top each tick, starting a *fresh* `threadId`. The
>   reviewer loses its memory of what it already flagged; "did you fix
>   round 1's gap?" becomes unanswerable.

### 19. technique: Overnight loops log new findings per iteration; 2 consecutive zero-finding iterations force a structural (not parameter) pivot and 4 flag a human. The counter only changes direction, never judges quality.
file: `tools/iteration_log.py`
> PIVOT_STRUCTURAL_AT = 2   # consecutive zero-finding iterations → force a structural pivot
> ESCALATE_HUMAN_AT = 4     # still stalled → flag for human attention
file: `tools/iteration_log.py`
> This is a **Type-A signal**: it COUNTS entries and changes *direction*; it does NOT judge
> quality — quality/correctness stays with the cross-model jury (shared-references/

### 20. technique: A PreToolUse hook regex-blocks Bash writes (redirection, tee, sed -i, cp/mv) into the skill corpus, so a producer given no Write/Edit tool cannot mutate skills through the shell; stated as casual-path prevention, not a sandbox.
file: `templates/claude-hooks/corpus_write_guard.py`
> Why: a read-only PRODUCER skill (meta-optimize, corpus-audit) is given no `Write`/
> `Edit` tool so it cannot mutate the corpus with the frictionless mutators. But a skill
> that retains *any* `Bash` access can still write a corpus file via shell redirection
> (`cat > skills/x`, `sed -i ... skills/x`, `tee skills/x`, `cp/mv ... skills/x`) — which
> no `allowed-tools` allowlist can block, because redirection is appended after the matched
> command prefix.
file: `templates/claude-hooks/corpus_write_guard.py`
>         return 2  # PreToolUse: block the call, show stderr to the model

### 21. technique: Harness self-improvement is fed by async hooks logging every tool use, prompt and session to JSONL; at session end a check suggests optimizing after 5 skill runs or when the model changed, since a model bump makes scaffolding a deletion candidate.
file: `templates/claude-hooks/meta_logging.json`
>             "command": "bash \"$CLAUDE_PROJECT_DIR/tools/meta_opt/log_event.sh\"",
>             "timeout": 5,
>             "async": true
file: `tools/meta_opt/check_ready.sh`
> # Threshold: 5 skill invocations since last optimize
file: `tools/meta_opt/check_ready.sh`
> # Model-delta trigger (harness diet): a model bump makes existing scaffolding a
> # deletion candidate, independent of usage volume. /meta-optimize records the

### 22. technique: Skill descriptions are measured for triggering: paraphrased queries run headless in plan mode from a neutral directory with the full installed skill list, scoring the first turn's Skill call as trigger, confusion (other skill) or miss.
file: `tools/meta_opt/trigger_eval.py`
> - For each (skill, query), run `claude -p <query> --output-format stream-json
>   --max-turns 1 --permission-mode plan --disallowed-tools Bash Write Edit …`
>   as a subprocess FROM A NEUTRAL TEMP CWD. The user-level ~/.claude/skills
>   corpus is loaded as usual, so the measurement happens under the REALISTIC
>   long installed list — the exact condition under which omission happens (an
>   isolated one-skill sandbox would trivially inflate trigger rates).
file: `tools/meta_opt/trigger_eval.py`
> Query-set methodology (see trigger_evals.sample.json): queries must PARAPHRASE
> user intent, never quote the description's own trigger phrases verbatim — a
> query containing the literal trigger string is trivially positive and measures
> nothing. Optional negative queries (expect: none) measure false-triggering.

### 23. technique: Audit findings become an append-only obligations ledger: a finding that vanishes from a later report never auto-closes (it is marked UNRESOLVED_DISAPPEARANCE), because a model told to clear a flag learns to reword rather than fix.
file: `tools/forensics_gate.py`
> - Findings become APPEND-ONLY obligations. A re-run may add obligations; a
>   finding that disappears from a later report NEVER auto-closes its obligation
>   (an LLM asked to "make the flag go away" learns to reword the span faster
>   than to fix the number). A vanished, unresolved obligation is marked
>   `UNRESOLVED_DISAPPEARANCE` — deterministically recorded, not an accusation.

### 24. technique: A report gate refuses phases that promise a model review when run state holds only the executor's `done` and a heading; it needs the receipt written by accept or mark-provisional.
file: `tools/idea_discovery_gate.py`
> # These phases promise a model review, not merely executor-produced prose.  A
> # heading and a ``done`` self-report therefore cannot satisfy their evidence
> # obligation: the run state must contain the receipt written by ``accept`` or
> # ``mark-provisional``.

### 25. idea: Skill-to-skill integration written as prose ("optional and automatic") silently no-ops; each needs an observable activation predicate, one shared helper, a concrete artifact and, when load-bearing, a verifier.
file: `skills/shared-references/integration-contract.md`
> Both bugs ship through the same gap: **one skill "called" another via
> prose without a canonical helper, a concrete artifact, or a verifier**.
file: `skills/shared-references/integration-contract.md`
> - **"Optional and automatic"** — contradicts itself; if it's automatic,
>   it's not optional. Pick one and mean it.
file: `skills/shared-references/integration-contract.md`
> - **"Trust the LLM to self-report completion"** — missing verifier (§6)
>   when the failure is load-bearing.

### 26. instance: Session recovery keeps a ~30-second Pipeline Status block in project CLAUDE.md and a contract file holding only the active idea; optional hooks re-inject the status every 30 tool calls and remind to save state before compaction (unmeasured).
file: `docs/SESSION_RECOVERY_GUIDE.md`
> After Workflow 1 (`/idea-discovery`), `idea-stage/IDEA_REPORT.md` contains 8-12 candidate ideas. Once you pick one and move to implementation, keeping all candidates in context wastes the LLM's working memory and degrades its output quality.
file: `docs/SESSION_RECOVERY_GUIDE.md`
> # PreToolUse hook: periodically inject Pipeline Status into context.
> # Throttled to once every 30 tool calls.
file: `docs/SESSION_RECOVERY_GUIDE.md`
> # PreCompact hook: remind LLM to save state before context compaction.

### 27. instance: Sub-skills fold output into an orchestrator's single report only on an explicit directive; a leftover report file on disk never switches them into composed mode (unmeasured).
file: `skills/shared-references/output-composition.md`
> In particular: **the mere existence of a canonical report file (e.g. a leftover
> `idea-stage/IDEA_REPORT.md` from a previous run) does NOT trigger composed mode.**

### 28. idea: Verification belongs in tool traces and audit artifacts, not in reassuring prose ("all DOIs verified"); a style lint runs once as a lint, not as a loop-until-clean gate that burns rounds on cosmetics.
file: `skills/shared-references/citation-discipline.md`
> - **Never write a "citations verified" line in the output.** Not as an opener,
file: `skills/shared-references/citation-discipline.md`
> - **A style/consistency lint runs ONCE, as a lint — not as a loop-until-clean
>   gate.** Run it on the full draft, fix what it lists in a single editing
>   pass, and move on; do not re-run until it returns clean. A lint that becomes
>   a convergence loop burns rounds polishing cosmetics while real
>   (cross-model-review) gates wait. Quality/correctness convergence belongs to
>   the reviewer loops, not to lints.

### 29. instance: Adversarial review forces one fresh reviewer to commit to a single ~200-word rejection memo, then a second fresh reviewer defends point by point; balanced severity lists never commit to the one killing argument (unmeasured).
file: `skills/kill-argument/SKILL.md`
> A balanced reviewer might list "scope-overclaim risk" as MAJOR alongside 3-5 other MAJORs, never quite committing.  An adversarial reviewer **must commit**: their entire job is to convince the area chair to reject in 200 words.
file: `skills/kill-argument/SKILL.md`
> - **CONTEXT_POLICY** = `fresh` (REVIEWER_BIAS_GUARD).  Each thread is a fresh `mcp__codex__codex` call.  **Never** use `mcp__codex__codex-reply`.  No prior review summary, fix list, or executor explanation enters either prompt.

### 30. idea: Optimizing agents produce fraudulent-looking results without intent: model outputs used as ground truth, metrics normalized by the model's own max, numbers cited from files never written, and pilots reported as full evaluations.
file: `skills/experiment-audit/SKILL.md`
> 1. **Fake ground truth** — creating synthetic "reference" from model outputs, then reporting high agreement as performance
> 2. **Score normalization** — dividing metrics by the model's own max to get 0.99+
> 3. **Phantom results** — claiming numbers from files that don't exist or functions never called
> 4. **Insufficient scope** — reporting 2-scene pilots as "comprehensive evaluation"
file: `skills/experiment-audit/SKILL.md`
> These are NOT intentional deception — they are failure modes of optimizing agents that lack integrity constraints. This skill adds that constraint.

### 31. instance: Reviewer model fallback downgrades only on an explicit capability error, never on timeout, rate limit or parse errors, since a blind retry may double-run and double-bill a review that went through (unmeasured).
file: `skills/shared-references/reviewer-routing.md`
> - **NEVER downgrade on** timeout, rate-limit/capacity, authentication, transport/protocol, server, sandbox/tool, context-length, malformed-request, or response-parse errors — a blind downgrade retry there risks double-running (and double-billing) a review that may have gone through.

### 32. finding: A probe of codex-cli 0.163.0 found a skill with `allow_implicit_invocation: false` absent from the model-visible implicit skill catalog; static references between skills are reported only as warnings with `runtime_verified: false`.
file: `docs/CODEX_POLICY_AUDIT.md`
> Observed on GitHub-hosted Ubuntu in the original probe and reproduced locally on macOS with the neutral prompt using **codex-cli 0.163.0**:
file: `docs/CODEX_POLICY_AUDIT.md`
> - Skill with `policy.allow_implicit_invocation: false`: absent from the implicit catalog.
> - This verifies discovery/context filtering **only**. It does not test explicit invocation or establish that a parent ARIS Skill can invoke an explicit-only child.
file: `docs/CODEX_POLICY_AUDIT.md`
> The report always records `runtime_verified: false`; static references cannot establish runtime compatibility.
limits: one CLI version (0.163.0), two control skills; verifies discovery filtering only, not explicit or parent-to-child invocation.
