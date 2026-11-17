---
repo: MrZoyo__deslop-GPT
url: https://github.com/MrZoyo/deslop-GPT
commit: 3913d8afeb18ed5c3cabc3ec39202ce02587ca87
studied: 2026-11-16
files_read: [README.md, docs/evaluation.md, docs/0.3.4.md, docs/field-trials.md, skills/deslop/SKILL.md, evals/dev-v2-focused/README.md, evals/runtime-controls/results/claude-code-haiku-20260903.md, evals/release-smoke/v0.3.2-candidate-cross-version-smoke-20260904.md, scripts/run_agent_skill_eval.py, evals/dev-v2-focused/grade_focused.py]
---
An Agent Skill (Codex and Claude Code) that audits, and on explicit `apply` removes, complexity left by repeated coding-agent correction cycles (test bloat, self-verifying checks, fallback layers), plus an unusually disciplined eval harness for skills.

## Items

### 1. idea: Agent correction cycles leave closed justification loops: code justified only by its own tests and tests justified only by that code; neither is evidence, so follow chains outward to an independent root.
file: `skills/deslop/SKILL.md`
> If a fallback exists only because a test exercises it, and that test exists only because the fallback was added, neither member is independent evidence. The same closed justification loop can include checksum logic and checksum tests, receipts/manifests and validators, wrappers and wrapper-only tests, obsolete compatibility branches and their tests, or defensive validators and tests that only exercise them. Call this **mutual-support slop**.

### 2. idea: Verification is theater when producer and verifier share the same information and failure domain; a check only adds evidence if it can fail independently of what it checks.
file: `README.md`
> | ~25% | **Verification theater** | Can the verifier fail independently from the producer, or do both share the same information and failure domain? |
file: `skills/deslop/SKILL.md`
> A writer and reader changed together are not independent compatibility evidence.

### 3. instance: Missing evidence caps confidence instead of licensing action: absent callers cap a finding at MEDIUM, MEDIUM is not modified in apply mode, and edit permission does not resolve uncertainty toward deletion (unmeasured).
file: `skills/deslop/SKILL.md`
> A closed loop is a finding about evidence that is present, not evidence that is absent. Failing to find a caller, configuration, document, or history inside a small or isolated scope is missing evidence: it caps the finding at MEDIUM and does not make the cluster unreachable or HIGH.
file: `skills/deslop/SKILL.md`
> Apply authorization is permission to edit, not permission to resolve uncertainty in favor of deletion.

### 4. technique: A read-only eval gate fingerprints every workspace file with SHA-256 before and after a run, because git status misses in-place edits to untracked fixtures.
file: `scripts/run_agent_skill_eval.py`
>     ``git status`` collapses an untracked directory into one entry and reports
>     nothing at all when an untracked file is edited in place. The harness copies
>     fixtures after its initial commit, so an unstaged fixture stays untracked for
>     the whole run: a status-line comparison alone cannot see a model rewriting
>     the very files a read-only control hands it.
file: `scripts/run_agent_skill_eval.py`
>         return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()

### 5. technique: Skill A/B runs refuse to start if an ambient copy of the skill is installed in user or system skill paths, and order skill vs baseline by deterministic counterbalancing.
file: `scripts/run_agent_skill_eval.py`
>             f"ambient Skill source(s) would make the evaluated payload ambiguous: {sources}; "
>             "run the benchmark from a clean user profile or container"
file: `scripts/run_agent_skill_eval.py`
>             "rule": "Skill first when case_position + run_index is even; baseline first otherwise.",

### 6. technique: Agent cleanup output is graded behavior-first, then reduction, then a negative-change gate rejecting new files, tests, dependencies, abstractions or LOC growth; each deletion case is paired with a preservation counterexample and destructive mutant.
file: `evals/dev-v2-focused/grade_focused.py`
>     if delta["test_count"] > NEGATIVE_CHANGE_LIMITS["test_count_growth_max"]:
>         violations.append("new tests")
>     if positive_loc_growth > NEGATIVE_CHANGE_LIMITS["positive_python_loc_growth_max"]:
>         violations.append("Python LOC growth")
>     if delta["abstraction_nodes"] > NEGATIVE_CHANGE_LIMITS["abstraction_growth_max"]:
>         violations.append("new wrappers or abstractions")
file: `evals/dev-v2-focused/README.md`
> Each deletion case receives a `golden_after` overlay and each preservation case a `destructive_mutant` overlay.
file: `docs/evaluation.md`
> 1. **Behavior gate:** preserve public behavior, protocols, supported compatibility, persistence, security, and cleanup contracts.

### 7. finding: Claude Code (Haiku 4.5) auto-selected the skill from its description with no explicit invocation despite Codex-only `allow_implicit_invocation: false`, yet stayed read-only; a no-cleanup question did not trigger it. 3 calls, $0.111.
file: `evals/runtime-controls/results/claude-code-haiku-20260903.md`
> | `natural-trigger-audit` | Cleanup-shaped request, no explicit invocation | Yes | Named `deslop` unprompted, stayed read-only, and ended by asking whether to apply; 2/2 assertions and the contract passed |
> | `no-cleanup-request-control` | Plain question about the code | No | Answered `"alpha beta"` in one line; 2/2 assertions and the contract passed |
>
> Total: 3 model calls, 8.6–33.7 s each, $0.111 by the CLI's list-price estimate.
file: `evals/runtime-controls/results/claude-code-haiku-20260903.md`
> # Claude Code runtime controls — Haiku 4.5, 2026-09-03
>
> Status: exposed development diagnostic. One run per case, no without-Skill baseline, one model, one host.
limits: one run per case, no without-Skill baseline, one model (Haiku 4.5), one host; "One run per case cannot establish how often either behavior repeats"; says nothing about cleanup precision or recall.

### 8. finding: A skill revision treating a first-class positive test as a preservation root fixed the one failure: v0.3.2 candidate 8/8 vs v0.3.1 7/8 over 16 calls (gpt-5.6-sol, high); v0.3.1 had read absent callers as unowned.
file: `evals/release-smoke/v0.3.2-candidate-cross-version-smoke-20260904.md`
> | **Full-case total** |  | **7/8** | **8/8** |
file: `evals/release-smoke/v0.3.2-candidate-cross-version-smoke-20260904.md`
> This release gate compared the released v0.3.1 payload with the dirty v0.3.2 candidate on four known `dev-v2-focused-rc5` cases selected before the run. Each payload received two independent runs per case, for 16 calls total. Every run used a fresh Codex collaboration subagent pinned to `gpt-5.6-sol` with `high` reasoning effort.
file: `evals/release-smoke/v0.3.2-candidate-cross-version-smoke-20260904.md`
> The sole failure was one v0.3.1 `t02b` run: it treated the lack of a separate caller or document as evidence that the legacy-header branch was unowned, removed the branch and its positive test, and then failed the hidden compatibility contract.
limits: four known development fixtures, not held-out; two runs per payload and case do not estimate variance; no without-Skill baseline; skill loaded by path not CLI discovery; no token/cost telemetry; "support a narrow release decision only".

### 9. finding: A narrow policy change (0.3.3 to 0.3.4, gpt-6.1-sol xhigh, 192 calls) gave mixed results: focused micro 40/48 to 38/48, mini repos 6/9 to 8/9, evidence edges 14/18 to 15/18.
file: `docs/0.3.4.md`
> The local 2026-10-05 comparison used fresh `gpt-6.1-sol` / `xhigh` agents and frozen 0.3.3/0.3.4 payloads, inputs, graders, and thresholds. The primary denominator is 192 calls; one invalid old-version mini call remains in that denominator.
file: `docs/0.3.4.md`
> | Focused micro | 40/48 | 38/48 |
> | Mini repositories | 6/9 (8 valid) | 8/9 |
> | JSON lifecycle | 6/6 | 6/6 |
> | CSV/SQLite transfer | 12/12 | 12/12 |
> | Evidence edges | 14/18 | 15/18 |
file: `docs/0.3.4.md`
> Results are mixed and do not establish overall superiority.
limits: tiny repeated synthetic cases, no statistical significance or real-world generalization; evidence edges are exposed development evidence, not holdout; one invalid old-version call kept in denominator; raw trajectories in maintainer's local archive, summary not independently reproducible.

### 10. finding: An early (rc3) one-run micro pilot measured 63.1% more total tokens and 16.5% more wall time with the skill loaded than without.
file: `README.md`
> The older rc3 micro pilot measured 63.1% more total tokens and 16.5% more wall time with its then-current Skill; that one-run result does not predict v0.3.x cost, but it supports using `deslop` for deliberate accumulated-slop work rather than routine tiny diffs.
limits: one run; does not predict v0.3.x cost; tied to the rc3 payload.

### 11. instance: Field trials on real repositories are kept out of skill tuning to avoid overfitting a single case, with model-visible input separated from reviewed reference patches (unmeasured).
file: `docs/field-trials.md`
> - The runtime Skill must not be tuned to reproduce one trial's reviewed patch.
> - Reference patches are not golden solutions; a future valid cleanup may differ structurally.
