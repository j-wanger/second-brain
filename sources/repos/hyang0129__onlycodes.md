---
repo: hyang0129__onlycodes
url: https://github.com/hyang0129/onlycodes
commit: 7548222e5f33b4e760b3cbeb193e5403f8e2e6cc
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, paper/00_abstract.md, paper/03_method.md, paper/04_experimental_setup.md, paper/05_results.md, paper/06_discussion.md, paper/99_limitations.md, paper/q1_edit_friction_investigation.md, paper/q2_token_gap_investigation.md, paper/q3_capability_tie_investigation.md, paper/data/scripts/q3_unanimous_pass.py, docs/adr-0002-arm-collapse-gate.md, docs/adr-0005-verbatim-grading.md, exec_server/exec-server.js, exec_server/codebox.py, swebench/runner.py]
---
A benchmark harness comparing coding agents (Claude Code, Codex CLI) with their native tool surface against the same agent restricted to a single `execute_code` MCP tool, on SWE-bench and a hidden-grader artifact suite, with a workshop-paper outline of the results.

## Items

### 1. finding: Restricting the agent to one execute_code tool changes cost, not pass rate: cache-adjusted cost -24.6% (Artifact/Claude, p=7.4e-14), -6.7% (Artifact/Codex, NS), +14.4% (SWE-bench/Claude, NS), -19.9% (SWE-bench/Codex, p=2.0e-9).
file: `paper/05_results.md`
> - Artifact / Claude cost-adj: `\respct{paired_contrasts}{artifact:claude:code_only-vs-bash_only:cost_adj:mean_delta}{...:mean_b}` → −24.6%, p = 7.4×10⁻¹⁴ (***)
> - Artifact / Codex cost-adj: −6.7%, p = 0.25 (NS, label "directional cheaper")
> - SWE-bench / Claude cost-adj: +14.4%, p = 0.12 (NS, label "directional costlier")
> - SWE-bench / Codex cost-adj: −19.9%, p = 2.0×10⁻⁹ (***)
file: `paper/05_results.md`
> **Claim.** Pass-rate column in Table 1 is NS in all four cells — the cost asymmetry lives in *how* the agent arrives at the answer, not whether it arrives.
file: `paper/04_experimental_setup.md`
> - Claude Code — `claude-sonnet-4-6`, CLI version `\result{claude_cli_version}`, invoked with `--dangerously-skip-permissions --no-session-persistence`.
> - Codex CLI — `gpt-5.5`, CLI version `\result{codex_cli_version}`, invoked with `--dangerously-bypass-approvals-and-sandbox`.
limits: file is "A DETAILED OUTLINE NOT THE ACTUAL PAPER DRAFT"; 3 seeds per (task, arm), task as unit of inference, paired Wilcoxon; 93 artifact and 100 SWE-bench instances; cost is cache-adjusted, not billed; one model per agent.

### 2. finding: The SWE-bench/Claude cost penalty is a failure cost: on the unanimous-pass subset (n=49) the +14% gap collapses to +4% (NS, t=+0.40); doomed runs burn 20-36% more under restricted arms.
file: `paper/q3_capability_tie_investigation.md`
> 3. **The Claude SWE-bench exception is a cost-of-failure effect, not a cost-of-modification effect**: when we re-run the headline-style cache-adjusted cost pipeline on the unanimous-pass subset alone, Claude SWE-bench's onlycode cost gap shrinks from +14% to +4% and goes statistically null (paired t = +0.40, n=49). The full-set gap originates on instances every arm fails, where bash_only and onlycode burn 20–36% more on doomed attempts — consistent with the edit-friction mechanism proposed for Q1, applied to extended failed-run trajectories rather than to per-edit cost.
limits: investigation note v3, "corrected after Opus reviewer + user pushback"; cache floor recomputed on the subset; one model (claude-sonnet-4-6).

### 3. finding: Edit friction: when edits must be written as Python scripts, Claude's extra output tokens track edit volume (Spearman rho +0.49, p < 10^-6, n=100); output tokens +39.9% overall on SWE-bench.
file: `paper/q1_edit_friction_investigation.md`
> | **Headline (M3, agent-actual)** | Spearman ρ(Δ_edit_chars, Δ_output_tokens) | **+0.49, p < 10⁻⁶, n=100** | `\result{edit_friction}{rho_edit_chars}` |
file: `paper/05_results.md`
> - Claude SWE-bench output Δ: `\respct{paired_contrasts}{swebench:claude:onlycode-vs-baseline:output_tokens:mean_delta}{...:mean_b}` → +39.9%; p = `\resp{...:output_tokens:wilcoxon_p}` → 4.8×10⁻¹⁰.
file: `paper/06_discussion.md`
> - **Edit-friction vs debug-loop confound.** The per-line tax is ~+22 tok/line on the both-PASS subset (n=37) but ~+63 tok/line on the both-FAIL subset (n=37). The current data cannot cleanly separate "edit verbosity proper" from "failed scripts → debug-iteration verbosity." Both are *consistent with* the edit-friction reading; we shouldn't claim isolation.
limits: earlier versions gave rho +0.23 (gold patch, superseded) and +0.36; authors cannot separate edit verbosity from debug-loop verbosity; part of the gap is fixed-cost regime verbosity.

### 4. finding: A code-execution tool saves input tokens by thinning the output tail, not by compressing outputs: on Codex SWE-bench p99 per-call output drops from 40 154 to 16 736 chars while the median rises; the "MCP output compression" hypothesis is falsified.
file: `paper/q2_token_gap_investigation.md`
> - p99 collapses from 40 154 (= the `max_output_tokens=6000` ≈ 40 154-char ceiling for `exec_command`) to 16 736.
file: `paper/q2_token_gap_investigation.md`
> **Investigation arc:** the literal "MCP output compression" hypothesis is false (the wrapper *adds* JSON-escape bytes; the median per-call output is *larger* under `execute_code` than under `exec_command`). The input-token wins are real but driven by two cleaner mechanisms that don't reduce to "compression":
file: `paper/q2_token_gap_investigation.md`
> **Why Claude SWE-bench reverses sign:** every per-call signal favors onlycode (median equal, p99 −44 %, max −82 %), but the agent needs more rounds (L +17 %) to converge. Per-call cleanliness × inflated round count = net loss. The H2 finding still holds; it just doesn't dominate.
limits: four (agent x benchmark) cells; H2 does not hold for Codex Artifact (p99 rises); bash_only control reproduces neither signal.

### 5. finding: Early pilot: on 12 artifact tasks x 1 run, the code-only arm used 30.2% fewer turns and 38.2% lower cost at equal 12/12 pass rate; the repo's own agent instructions mark this framing superseded.
file: `README.md`
> ## Headline Results (artifact seed-v1, 12 tasks × 1 run)
file: `README.md`
> | Pass rate | 12/12 | 12/12 | — |
> | Total turns | 44 | 63 | **−30.2%** |
> | Total cost (USD) | 0.5660 | 0.9152 | **−38.2%** |
file: `CLAUDE.md`
> The old "Code Mode hypothesis" framing in those files is **superseded** by the regime-dependent sign-flip finding
limits: 12 tasks, 1 run, seed-v1; superseded by the 3-seed paper results above.

### 6. technique: The code tool's description steers context economy: persistent Python REPL per cwd ("do not re-read a file you already loaded"), output clipped at 16 KB, helper functions for outline/slice reads, and an exact-once edit that returns a diff preview so no re-read is needed.
file: `exec_server/exec-server.js`
> const RESPONSE_CLIP_BYTES = 16 * 1024;
file: `exec_server/codebox.py`
>     Raises ValueError if ``old`` is missing or matches more than once,
>     so the caller cannot silently corrupt the file. On success, returns
>     a small diff-style context preview (3 lines on each side of the
>     change) so the caller does not need a follow-up read to verify.
file: `exec_server/exec-server.js`
>   // Non-retryable — return error directly, let Claude revise

### 7. technique: Test-run helper appends the source of up to 3 failing tests to the tool result, because agents missing that context was the biggest cause of wasted retry loops.
file: `exec_server/codebox.py`
>     For test-runner commands (``pytest``, ``runtests.py``, ``unittest``)
>     that exit non-zero, the source of the failing tests detected in the
>     output is appended (up to 3 tests). This is the single biggest cause
>     of wasted retry loops in onlycode runs (agent forgot the test mocks
>     ``utcnow`` etc.) — surface the test source the first time around so
>     the next iteration has the context it needs.

### 8. technique: Tool-level retry and fallback: a transient failure is retried once; a second failure tells the agent to use built-in Bash, and two fallbacks in a session add a reliability warning; non-retryable errors go straight back for the model to revise.
file: `exec_server/exec-server.js`
>   if (classification1 === "retryable") {
>     // Retry once on transient error
file: `exec_server/exec-server.js`
>         ? "WARNING: Two fallbacks in this session. execute_code may be unreliable for this workload."
file: `exec_server/exec-server.js`
>       text: "[FALLBACK] execute_code failed twice. Consider using built-in Bash for this invocation.",

### 9. technique: Separate the agent workspace from grading: the agent runs in a disposable history-stripped container, only its diff crosses to an unmodified official image for grading, which removed three harness bugs and ~565 LoC.
file: `docs/adr-0005-verbatim-grading.md`
> **The seam is `predictions.jsonl` → `report.json`.** Concern A does not know how
> grading works; Concern B does not know how the patch was produced.
file: `docs/adr-0005-verbatim-grading.md`
> - **~565 LoC of custom grading deleted.** `swebench/container_test.py` (gold gate,

### 10. technique: Cost comparisons under uncontrollable prompt caching: credit each cache-cold first turn up to the arm's median first-turn cache read, so run order does not decide cost; per-run nonces in the tool list can break prefix caching.
file: `paper/data/scripts/q3_unanimous_pass.py`
>     with moved = max(median_floor, first_call_cache_read) - first_call_cache_read.
file: `paper/03_method.md`
> **[Fact — No vendor offers a cache-isolation knob.]** Across the four surfaces this paper touches (Anthropic Messages API, Claude Code CLI, OpenAI Responses API, OpenAI Codex CLI), no documented parameter, flag, environment variable, or namespace knob forces a cache miss or scopes cached tokens to a single caller.
file: `swebench/runner.py`
> def generate_isolation_nonce(instance_id: str, arm: str, run_idx: int) -> str:

### 11. idea: In agent evals with repeated seeds, treat the task as the unit of inference: collapse seeds to a per-task mean and test paired per-task differences, rather than counting seeds as samples.
file: `paper/04_experimental_setup.md`
> **Unit of inference is the task, not the seed.** Seeds within a `(task, arm)` cell are replicates of the *same task*, not independent samples of the population of interest; treating them as the unit of inference inflates n and confuses noise sources.

### 12. instance: Arm-collapse gate: before building a full task suite, check that the two tool-surface arms produce divergent tool-call sequences, or the benchmark is not isolating the axis it claims to (unmeasured; ADR status Proposed).
file: `docs/adr-0002-arm-collapse-gate.md`
> > Tool-rich and code-only arms show no separation because the artifact-output
> > constraint itself forces both arms into the same write-a-file workflow,
> > flattening the axis the benchmark is trying to isolate.
