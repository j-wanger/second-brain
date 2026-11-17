---
repo: sjarmak__codeprobe
url: https://github.com/sjarmak/codeprobe
commit: 2495927394414509f707601f1b3f22b29b158f62
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/scoring_model.md, docs/CALIBRATION.md, docs/trace_quality.md, docs/conventions/zfc-compliance.md, docs/conventions/validity-triage.md, docs/evaluations/r0-file-read-k3-2026-07-29.md, docs/evaluations/r0-seed1-preflight-2026-07-29.md, docs/qa/codeprobe_calibration_run_2026_04_30.md, docs/qa/codeprobe_verify_run_2026_04_30.md, reports/e2e-verification-2026-04-09.md, src/codeprobe/analysis/validity.py, src/codeprobe/calibration/gate.py, src/codeprobe/core/bias_detection.py, src/codeprobe/core/scoring/ir.py, docs/investigations/codeprobe-4cl6/uncapped.md, docs/investigations/codeprobe-aupz/eval_writeup.md, docs/investigations/codeprobe-aupz.3/proposal.md, docs/investigations/codeprobe-evjr-r4/eval_writeup.md, docs/investigations/codeprobe-2txc/eval_writeup.md, docs/investigations/codeprobe-riad/eval_writeup.md, docs/investigations/codeprobe-ttwq/eval_writeup.md, docs/investigations/codeprobe-ur8d/README.md, docs/investigations/codeprobe-x7p3/eval_writeup.md, docs/investigations/codeprobe-3oms/eval_writeup.md, docs/investigations/codeprobe-jf28/3way-sweep.md, docs/investigations/codeprobe-jf28/preamble-v2-smoke.md, docs/investigations/codeprobe-s6o/writeup.md, docs/investigations/codeprobe-a8r/quota-exclusion.md, docs/investigations/kubernetes-mcp-pilot-timeout-bug/findings.md, docs/investigations/codeprobe-tsi9.12/design.md, docs/oracle_curator.md, docs/validation/br7_reviewer_prompt.md, src/codeprobe/preambles/sourcegraph.md, src/codeprobe/core/preamble.py, src/codeprobe/core/turn_cap.py, src/codeprobe/core/tool_surface_audit.py, src/codeprobe/core/capability_preflight.py, src/codeprobe/core/mcp_policy.py, src/codeprobe/core/isolation.py, src/codeprobe/core/executor.py, src/codeprobe/mining/oracle_curator.py, src/codeprobe/skills_data/codeprobe-interpret/SKILL.md]
deepened: 2026-11-16
---
CodeProbe is a Python harness that mines coding-agent evaluation tasks from a repository's merged PRs, runs several agent configurations (model, tools, preamble) against them in isolated worktrees and containers, and scores and ranks them on quality, cost, tokens and latency.

## Items

### 1. finding: in a 5-repo comprehension preflight, pair yield was 0.429 to 0.857; 29 of 30 excluded candidates had no file-read footprint because the agent only used Grep. Requiring one source-file Read lifted K=3 yield to 70/70.
file: `docs/evaluations/r0-seed1-preflight-2026-07-29.md`
> | marshmallow | 6 | 7 | 0.857 | pass |
> | isort | 11 | 14 | 0.786 | fail |
> | gunicorn | 7 | 16 | 0.438 | fail |
> | requests | 6 | 14 | 0.429 | fail |
file: `docs/evaluations/r0-seed1-preflight-2026-07-29.md`
> Of 30 excluded candidates, 29 lacked a repository file-read/write footprint.
> The remaining requests task had an oracle chain that did not resolve against
> the pinned SCIP file universe. Search-only `Grep` navigation was the dominant
> empty-footprint shape: its query proves that a search happened, but not which
> repository file the agent opened.
file: `docs/evaluations/r0-file-read-k3-2026-07-29.md`
> The final AOA build contains 70 identical task pairs and 420
> `MeasurementObservationV1` observations (70 tasks × two admission arms ×
> three seeds).
limits: five repositories (marshmallow, isort, requests, gunicorn, rich), 210 trials in the preflight and 630 in the K=3 campaign; models claude-sonnet-4-6 and claude-haiku-4-5 with Bash disallowed; one isort baseline trial used only Grep and was kept as a protocol exception; the Requests yield also depended on rebuilding an incomplete SCIP index.

### 2. technique: Infra-failure triage: typed error_category and verifier_error outrank everything, then completion, then terminal subtype, and agent-influenceable error text is checked last; infra casualties leave the reward mean and the interpret gate exits 2 until re-run.
file: `src/codeprobe/analysis/validity.py`
>     if task.error_category in _INFRA_ERROR_CATEGORIES:
>         return TrialClass.INFRA_FAILURE
>     if task.verdict == "verifier_error":
>         return TrialClass.INFRA_FAILURE
>     if task.status == "completed" or task.scoring_details:
>         return TrialClass.VALID
>     if task.result_subtype in _TERMINAL_RESULT_SUBTYPES or task.status == "failed":
>         return TrialClass.GENUINE_FAILURE
>     if _matches_infra_text(task):
>         return TrialClass.INFRA_FAILURE
file: `docs/conventions/validity-triage.md`
>   free text the *evaluated agent* can influence. If it outranked the terminal
>   subtype, an agent could get its own genuine `0.0` dropped from the reward mean
>   by narrating "connection refused" on the way to a turn-cap. Ranking it last
>   closes that: an agent cannot talk its way out of the reward population.

### 3. finding: One trial that overran the 32000-output-token CLI ceiling was recorded as a 0.0 and dragged its arm's mean from 0.72 to 0.645.
file: `docs/conventions/validity-triage.md`
> `with-sg-full` trial (0d4ec3ad) overran the 32000-output-token CLI ceiling, was
> recorded `status=error` with empty `scoring_details` and `automated_score=0.0`,
> and dragged that arm's mean 0.72 → 0.645.
limits: a single trial in one run (codeprobe-9tk flagship confirm run); arm size not stated.

### 4. technique: IR-style tasks are scored with a per-task scorer_family; default reward is F1 so a dump-the-repo answer (recall 1.0, precision about 0.02) scores about 0.04, and recall-only is a one-line per-task opt-in.
file: `src/codeprobe/core/scoring/ir.py`
>     Default family is ``oracle_overlap_f1`` — F1 penalises both over-
>     shipping (low precision) and under-shipping (low recall). Tasks where
>     dump-and-filter is fine (file-discovery / triage) opt into
>     ``oracle_overlap_recall`` and reward becomes pure recall.
file: `docs/scoring_model.md`
> * It penalises the adversarial-dump pathology (recall=1.0,
>   precision≈0.02 → F1≈0.04) at the headline level. Reviewers don't have
>   to dig into IR diagnostics to spot "this score is fake."
Note: `docs/conventions/zfc-compliance.md` and the `core/bias_detection.py` docstring still say IR reward is recall; the code and scoring doc say F1.

### 5. finding: A calibration triad scored synthetic null, golden and adversarial outputs through the production scorer: across 7 tasks null averaged 0.000, golden 1.000, adversarial (oracle tokens plus distractor noise) 0.223, all within bands.
file: `docs/qa/codeprobe_calibration_run_2026_04_30.md`
> | null | ≤ 0.1 | empty agent output should not credit any task |
> | golden | ≥ 0.9 | the expected solution should max out the rubric |
> | adversarial | ≤ 0.5 | echoing oracle tokens with distractor noise should leave precision low enough that the headline reward is at most partial credit |
file: `docs/qa/codeprobe_calibration_run_2026_04_30.md`
> | null | 7 | 0 | 100.0% | 0.000 |
> | golden | 7 | 0 | 100.0% | 1.000 |
> | adversarial | 7 | 0 | 100.0% | 0.223 |
limits: 7 tasks in the corpus; synthetic fixtures, not agent runs.

### 6. technique: Bias detection flags any config whose tool surface can reach a backend that produced the ground truth (MCP server, or grep when the agent has shell/Grep), as possibly tautological, without changing scores.
file: `src/codeprobe/core/bias_detection.py`
> When a config's MCP tool surface includes the same backend that produced
> the ground truth, comparisons against a baseline that lacks that backend
> become tautological: the with-MCP config recovers the GT because it
> called the grading rubric, not because the tool added value.
file: `src/codeprobe/core/bias_detection.py`
>                 f"{cfg.label!r} score may be tautological — ground truth was "
>                 f"built with {backend_label}, which is also available to the "
>                 f"agent via its MCP tool surface."

### 7. technique: A calibration profile for LLM curators is emitted only if a holdout has at least 100 tasks, at least 3 repos and inter-curator Pearson correlation at least 0.6; otherwise the command refuses, to avoid "calibration theatre".
file: `src/codeprobe/calibration/gate.py`
> * Pearson correlation between the two curators on the holdout set must be
>   at or above ``threshold`` (default 0.6).
> * Holdout must contain at least ``min_tasks`` rows (default 100).
> * Holdout must span at least ``min_repos`` distinct repositories
>   (default 3).
file: `docs/CALIBRATION.md`
> R11 exists to prevent "calibration theatre" — reporting a
> `calibration_confidence` number that is based on too little data to be
> meaningful. The code refuses to emit in that regime on purpose.

### 8. finding: In an end-to-end run, the plain baseline beat a Sourcegraph-MCP preamble config on mean score (0.45 vs 0.24 on codeprobe, 0.55 vs 0.47 on numpy) while the MCP arm used 2.4x and 1.4x the output tokens.
file: `reports/e2e-verification-2026-04-09.md`
> | Mean Score               | 0.45      | 0.24            | -0.21 (baseline wins)    |
file: `reports/e2e-verification-2026-04-09.md`
> | Total Output Tokens      | 7,445     | 17,841          | +10,396 (MCP 2.4x more)  |
file: `reports/e2e-verification-2026-04-09.md`
> | Mean Score               | 0.55      | 0.47            | -0.07 (baseline wins)    |
file: `reports/e2e-verification-2026-04-09.md`
> | Total Output Tokens      | 14,325    | 19,830          | +5,505 (MCP 1.4x more)   |
file: `reports/e2e-verification-2026-04-09.md`
> - Count: 5 tasks per repo
> - Source: local (no GitHub API needed)
> - Ground truth: grep-only (no Sourcegraph auth available)
limits: 5 tasks per repo, one run each, claude-sonnet-4-6, 180s timeout with several tasks hitting it and missing cost; ground truth grep-only; pass rate tied (1/5 and 2/5).

### 9. instance: (unmeasured) "ZFC" boundary: application code does IO, parsing, arithmetic and structural checks; semantic judgments (quality, difficulty, meaning) go to a model or the user, with a documented inventory of known heuristic violations and a blocking lint.
file: `AGENTS.md`
> Application code may perform IO, validation, mechanical parsing, deterministic
> arithmetic, and structural checks. Semantic judgments such as quality,
> difficulty, planning, or meaning belong to models or explicit user input, not
> keyword/regex heuristics or hardcoded thresholds.

### 10. instance: (unmeasured) Evaluation runs refuse to start outside a container because they run an agent with permissions skipped plus mined third-party verifier scripts; only the per-task worktree is writable and credentials enter by an environment whitelist.
file: `README.md`
> `codeprobe run` also refuses to start outside a container (error code
> `UNCONTAINED_REFUSED`): a run executes an autonomous agent with
> `--dangerously-skip-permissions` plus mined third-party test/verifier scripts
> directly on this machine, with the invoking user's full filesystem,
> credential, and network access.

### 11. finding: Max-turns sweep, 5 SDLC tasks, N=3: cap 50 gave mean reward 0.155 with 86.7% cap hits, cap 75 0.507, cap 90 0.502, uncapped 0.659 vs uncapped baseline 0.6831; one task needed 171 to 180 turns.
file: `docs/investigations/codeprobe-4cl6/uncapped.md`
> | 50 | 0.155 | −0.504 | 86.7% | $54 | collapsed |
> | 75 | 0.507 | −0.152 | 26.7% | $84 | recovered, plateau |
> | 90 | 0.502 | −0.157 | 33.3% | $100 | no gain over 75 |
> | ∞ | **0.659** | — | 0% | $89 | ceiling |
file: `docs/investigations/codeprobe-4cl6/uncapped.md`
> | mcn7 baseline (no MCP, uncapped) | 15 | 0.6831 | 0% | $69.11 | 1118s | 600,745 |
file: `docs/investigations/codeprobe-4cl6/uncapped.md`
> `0d4ec3ad` is **solvable but turn-expensive**: it succeeds at 0.827/0.828 —
> but only when allowed **171 and 180 turns**, roughly **2× the cap90 limit**.
file: `docs/investigations/codeprobe-4cl6/uncapped.md`
>    cap90 ($88.70 vs $99.64) because it had no expensive cap-hit failures
>    (cap90 spent $40 on 5 zero-reward cap-hits) and no resume overhead. The
limits: 5 tasks × N=3 per arm, claude-sonnet-4-6; the 75→∞ gap "is **not** statistically separable at N=3"; uncapped arm still had a 5400s wall-clock guard that killed one trial; baselines reused from an earlier run (mcn7).

### 12. technique: Per-trial turn cap precedence: CLI or experiment cap, then task override, then per-family default, then a global 75; SDLC is uncapped, narrow comprehension tasks get 50, and the winning rung is recorded.
file: `src/codeprobe/core/turn_cap.py`
> FAMILY_DEFAULT_MAX_TURNS: dict[str, int | None] = {
>     "sdlc": None,
>     "oracle_checks": 50,
> }
file: `src/codeprobe/core/turn_cap.py`
> DEFAULT_FAMILY_MAX_TURNS: int = 75
file: `src/codeprobe/core/turn_cap.py`
> collapses SDLC reward (87% of trials hit ``error_max_turns``) while being
> harmless for ``oracle_checks`` (those finish in <10 turns). The 4cl6
> retune then confirmed every finite SDLC cap depresses reward, so SDLC is
> left uncapped here.

### 13. instance: A silent turn-cap kill-switch gives the agent no signal to save partial work, so cut-off trials score zero; lacking a live turns-remaining channel, the fix chosen was cap retuning plus a static "turns are capped" preamble line (unmeasured).
file: `docs/investigations/codeprobe-aupz.3/proposal.md`
> The turn cap is a **silent, adapter-side kill-switch**. It is plumbed config → adapter → CLI flag, and the agent is never told it exists:
file: `docs/investigations/codeprobe-aupz.3/proposal.md`
> **No, not as a pure preamble rule.** The rule has nothing to read: `turns_remaining` is never present in the model's context (§3), and the model cannot reliably self-count agentic turns. A "≤ 5 turns left" instruction would be the agent guessing.
file: `src/codeprobe/preambles/sourcegraph.md`
> - Agent turns are capped per task. Repeated `{{sourcegraph_tool_prefix}}__read_file` calls
>   without progress can exhaust the cap.

### 14. finding: A preamble rule to use local tools for local files was ignored (544 MCP read_file calls, reward 0.075); blocking MCP read tools cut output tokens 53.5% and cost 21%, reward 0.323 vs baseline 0.197.
file: `docs/investigations/codeprobe-evjr-r4/eval_writeup.md`
> baseline           15    0.197    34.81    2.32      565     22251       100%
> with-sourcegraph   15    0.075    46.70    3.11     1027     53049         1%
> with-sg-narrow     15    0.323    36.88    2.46      622     24692       100%
file: `docs/investigations/codeprobe-evjr-r4/eval_writeup.md`
> SDLC suite this **cut output tokens 53.5 %** and **cost 21 %** versus full
file: `docs/investigations/codeprobe-evjr-r4/eval_writeup.md`
> zero SG usage is the intended behaviour. The verbal guard is **ignored** in
> `with-sourcegraph` (544 `read_file` calls on local files); blocking `read_file`
> makes the guard actually bind.
file: `docs/investigations/codeprobe-evjr-r4/eval_writeup.md`
> - **Small, high-variance sample.** N=3×5 with many 0.0 trials (failed
>   test-script verification). The reward gap narrow−baseline (+0.126) is within
>   plausible noise; do **not** claim narrow *improves* over baseline. The
limits: 5 SDLC tasks × N=3 per arm, claude-sonnet-4-6, max_turns 50; authors say the +0.126 gap is within noise and the result is family-specific (workspace is the indexed repo); `--allowedTools` only auto-approves, so `--disallowedTools` was needed to actually block.

### 15. technique: An MCP arm by default ("strict") blocks the built-in Grep, Bash, Glob and Read so the agent cannot silently fall back to baseline behaviour; "pragmatic" keeps Read, "loose" keeps everything with a validity warning.
file: `src/codeprobe/core/mcp_policy.py`
> When an :class:`ExperimentConfig` carries a non-empty ``mcp_config`` the
> executor previously left the agent's full built-in tool surface (Grep,
> Bash, Glob, Read, Write) alongside the MCP tools. This caused the
> "with-mcp" arm of an A/B comparison to silently fall back to baseline
> behavior whenever the model decided to skip MCP — yielding a tied
> score band that did not actually measure MCP at all
file: `src/codeprobe/core/mcp_policy.py`
> _HARD_BLOCKED_BUILTINS = ("Grep", "Bash", "Glob")
> # Strict additionally blocks local Read.
> _STRICT_BLOCKED_BUILTINS = (*_HARD_BLOCKED_BUILTINS, "Read")

### 16. technique: A tool-surface audit intersects each arm's declared tools with those each trial called and flags zero-call surfaces as abandoned, only for trials that ran, so an ignored tool is not read as a null effect.
file: `src/codeprobe/core/tool_surface_audit.py`
> accident: ``with-sg-narrow`` looked equivalent to ``local-only`` not
> because narrowing the surface is neutral, but because the agent declined
> the read-blocked surface and made ZERO Sourcegraph calls. That arm's
> "tooling effect" was really "the agent ignored the tooling" — an INVALID
> comparison masquerading as a null result.
file: `src/codeprobe/core/tool_surface_audit.py`
> Honesty boundary (bead A2): a surface with zero calls is only flagged as
> *abandoned* when the trial actually ran. Infra casualties (quota stubs,
> crashes) and trials whose tool usage was never captured are reported with
> an explicit non-abandonment reason instead — "the agent declined the tool"

### 17. technique: Before spending anything, each arm's requested knobs (MCP config, allowed/disallowed tools, max turns, permission mode) are checked against the adapter's declared capabilities and the run is refused on mismatch, with no override flag.
file: `src/codeprobe/core/capability_preflight.py`
> Experiment knobs used to silently no-op on non-Claude adapters: an
> "MCP-strict vs baseline" copilot A/B never blocked Grep/Bash/Glob/Read,
> so the report labelled arms as different configs while the numbers
> compared nothing (codeprobe-f7rl.26). This module checks each arm's
> requested knobs against the adapter's declared
> :class:`~codeprobe.adapters.protocol.AdapterCapabilities` — fail-closed,
> before any adapter spawns — and hard-refuses on mismatch. There is no
> override flag: a knob that cannot be enforced must not be compared.

### 18. technique: To force use of a remote code-search tool, local source is stashed during the trial and restored after, keeping agent-written files; a scaffold mode leaves 0-byte placeholders and overlays the agent's writes.
file: `src/codeprobe/core/isolation.py`
>     ``mode="hide"`` (default; codeprobe-jf28 behaviour) atomically
>     moves every non-kept top-level entry to a sibling stash on enter
>     and restores it on exit. Files the agent creates during the yield
>     window (e.g. ``answer.txt``) survive the restore; agent edits to
>     same-named entries win over the stash.
file: `src/codeprobe/core/isolation.py`
>     ``mode="scaffold"`` (codeprobe-2nw2) does everything ``hide`` does
>     AND leaves 0-byte placeholder files at every path under
>     :data:`_SCAFFOLD_EXTENSIONS` so the agent can edit-in-place. On
file: `docs/investigations/codeprobe-jf28/preamble-v2-smoke.md`
> > **Local source files are not present.** Your workspace does not contain
> > source code. You **MUST** use Sourcegraph MCP tools to discover, read,
> > and understand code before making any changes.

### 19. finding: An agent denied a field existed because the search index lagged 5 days; a "verify before denying existence" prompt rule plus index refresh lifted the task from 0.595 to 1.000 (3/3).
file: `docs/investigations/codeprobe-riad/eval_writeup.md`
> | ttwq-default-preamble-stale-index              | 3 | 0.571       | **0/3**  | $0.39     | 75.8s          |
> | 2txc-tuned-preamble-stale-index                | 3 | 0.595       | **0/3**  | $0.31     | 59.3s          |
> | **riad-refined-preamble-fresh-index** (this)   | 3 | **1.000**   | **3/3**  | $0.31     | 86.6s          |
file: `docs/investigations/codeprobe-riad/eval_writeup.md`
>   - Pre-refresh: indexed commit was `99742e36...` (2026-04-22), **5 days
>     behind** the local working tree (`329a7a46`, ancestor of `origin/main`).
file: `src/codeprobe/core/preamble.py`
>         "before concluding the identifier does not exist. Sourcegraph's "
>         "index can lag the working tree on recent commits. Do not "
>         "write a denial of existence based solely on a single empty "
>         "search.\n"
file: `docs/investigations/codeprobe-riad/eval_writeup.md`
> Both variables (preamble + index) changed between the 2txc reference and
> this run, so we cannot statistically separate their contributions from a
> single 3-trial cell. The qualitative evidence supports the following
limits: one task (oc_004), N=3 per cell; prompt change and index refresh changed together, so their contributions cannot be separated; same model and configuration otherwise.

### 20. technique: Every trial stores the fully rendered instruction and the resolved preambles in its metadata; this caught that an uncommitted preamble edit landed 35 minutes before an "default preamble" run, which had in fact measured the tuned one.
file: `src/codeprobe/core/executor.py`
>     if resolved_preambles:
>         metadata["resolved_preambles"] = resolved_preambles
file: `docs/investigations/codeprobe-2txc/eval_writeup.md`
> was modified (uncommitted) at **14:04 ET** on 2026-05-01. mcn7's earliest
> with-sg trial completed at **14:39 ET** — 35 minutes after the modification
file: `docs/investigations/codeprobe-2txc/eval_writeup.md`
> mcn7's writeup claims it ran under the "current default preamble." That
> claim is **wrong** — mcn7 effectively measured `with-sg-tuned-preamble`
> for SDLC. ttwq, by contrast, ran at **11:06 ET** (≈3 hours before the

### 21. finding: On 5 comprehension tasks all three configs scored 5/5, but MCP-only arms were cheaper: source-hidden MCP $1.20 and 46 calls vs local-tools baseline $2.25 and 84 calls (47% cheaper, 34% faster), the opposite of the SDLC cost result.
file: `docs/investigations/codeprobe-jf28/3way-sweep.md`
> | baseline | 5/5 (100%) | $2.25 | 467 s | 84 local (Read/Grep/Bash/Glob/Agent) |
> | with-sg-fixed | 5/5 (100%) | $1.49 | 381 s | 65 MCP-only |
> | **with-sg-isolated** | **5/5 (100%)** | **$1.20** | **306 s** | **46 MCP-only** |
file: `docs/investigations/codeprobe-jf28/3way-sweep.md`
> - **with-sg-isolated vs baseline:** 47% cheaper, 34% faster.
file: `docs/investigations/codeprobe-jf28/3way-sweep.md`
> codebase, 3 configs (`baseline`, `with-sg-fixed`, `with-sg-isolated`),
> single repeat. Run dir:
limits: 5 oracle_checks tasks, single repeat, quality saturated at 1.0 so only cost and tool use vary.

### 22. finding: After switching to recall reward, the MCP arm never beat baseline on any of 5 tasks over 30 trials (mean delta −0.211, Cohen's d −0.99); the trial-level CI excluded zero but the task-level CI did not, because n=5 tasks.
file: `docs/investigations/codeprobe-ur8d/README.md`
> * The sign flip first observed on `3ljz` (single repeat, mean_delta = −0.167)
>   **holds at N=3** (mean_delta = −0.211, Cohen's d = −0.99).
> * Across 30 trials the with-sourcegraph config **never beats baseline on any
>   task** — 3 task-level losses, 2 ties, 0 wins.
file: `docs/investigations/codeprobe-ur8d/README.md`
> | Trial-level paired (per repeat) | 15 | 14 |   −0.211   | [−0.329, −0.093]  |   −0.99   |    **yes**  |
> | Task-level mean (avg of 3 repeats) |  5 |  4 |   −0.211   | [−0.480, +0.058]  |   ~ −0.97 |     no      |
limits: 5 tasks × N=3 × 2 configs; recall-only metric, later replaced by F-beta scoring (x7p3); one task's MCP recall was deterministic because the agent chose to narrow scope to direct callers.

### 23. finding: The oracle's own construction, a single `git grep -lE`, scored mean F1 0.992 on an org-scale file-list pilot vs agents' 0.572 (baseline) and 0.399 (MCP); the metric measured regex reconstruction and the ranking was retracted.
file: `docs/investigations/kubernetes-mcp-pilot-timeout-bug/findings.md`
> | **mean (4 valid)** | | **0.992** | **0.572** | **0.399** |
file: `docs/investigations/kubernetes-mcp-pilot-timeout-bug/findings.md`
> Both agents lose to `grep` by a wide margin. The metric scores regex
> reconstruction, not repository understanding, and it has no room for
> judgment: baseline's `16e29353` transcript explicitly excludes `vendor/`
file: `docs/investigations/kubernetes-mcp-pilot-timeout-bug/findings.md`
> > oracle's reference implementation is the baseline arm's own tool, so
> > the result says nothing about the MCP. See
limits: 4 valid tasks from a 5-task kubernetes pilot; arms also differed on three axes at once, which the authors list as a further reason for retraction.

### 24. finding: A run's `--timeout` flag never reached the kill switch: across three runs every failed trial ended in a ~1.5s band around 300s (the mined per-task default) whether the flag was unset or 1200, while successes never approached 300s.
file: `docs/investigations/kubernetes-mcp-pilot-timeout-bug/findings.md`
> Across totally different task subsets failing in each run, every
> single failure clusters in a ~1.5s band around exactly 300s —
> regardless of whether `--timeout` was unset (implying a 3600s
> resolved value per `run_cmd.py:1273`) or explicitly set to 1200s.
> Successful tasks never approach 300s.
file: `docs/investigations/kubernetes-mcp-pilot-timeout-bug/findings.md`
> selected `min(AgentConfig.timeout_seconds, metadata.time_limit_sec)` and had
limits: three pilot runs on 5 mined kubernetes tasks; fixed in a later commit.

### 25. technique: Ground-truth file sets come from several search backends: files found by at least 2 are kept, files found by one go to an LLM curator (Haiku, bounded snippet, strict JSON keep/reject).
file: `docs/oracle_curator.md`
> | `>= min_backends` (def. 2) | **Tier 1.** Keep without LLM call.                 | `required`      |
> | exactly `1`                | **Tier 2.** LLM curator votes keep / reject.       | `supplementary` |
file: `docs/oracle_curator.md`
> keep / reject judgment to a model call (default Haiku via
> `core.llm.call_claude`). The prompt contains:
file: `src/codeprobe/mining/oracle_curator.py`
>     Tier-1: files reported by >= ``min_backends`` distinct backends are

### 26. instance: An LLM reviewer grades evidence, not code: one PASS/FAIL line per acceptance criterion citing an artifact path, no subjective words, vague criteria failed, test scripts run against oracle and empty solutions (unmeasured).
file: `docs/validation/br7_reviewer_prompt.md`
> - Subjective language is forbidden in justifications. No "looks good",
>   "seems reasonable", "high quality". Cite a concrete observation.
> - If an AC is itself vague (no concrete predicate, no oracle anchor),
>   fail it on the meta-criterion: "AC<n> FAIL: criterion not
file: `docs/validation/br7_reviewer_prompt.md`
> - A `test.sh` that returns 0 unconditionally is not evidence. If AC2
>   (test.sh non-vacuity) applies, you MUST run the script against both
>   the oracle reference solution and an empty solution and observe the
>   exit codes yourself.
