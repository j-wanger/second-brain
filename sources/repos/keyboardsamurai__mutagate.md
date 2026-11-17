---
repo: keyboardsamurai__mutagate
url: https://github.com/keyboardsamurai/mutagate
commit: c8f0961c1cc50eacd172778c96874ba09071784c
studied: 2026-11-16
files_read: [README.md, SKILL.md, CONTEXT.md, AGENTS.md, CHANGELOG.md, docs/validation.md, docs/eval_suite.md, docs/adr/0001-stryker-net-scratch-copy.md, docs/adr/0002-agent-caused-errors-block-once.md, docs/adr/0003-error-results-retried-once.md, docs/adr/0004-pending-and-final-unscored.md, docs/adr/0005-gate-deadline-and-recovery-advice.md, docs/adr/0006-pytest-collected-no-tests.md, docs/adr/0007-waive-apply-refused-in-agent-sessions.md, docs/adr/0008-usage-errors-exit-2.md, docs/adr/0009-session-id-precedence.md, docs/adr/0010-out-of-scope-boundaries.md, docs/adr/0011-live-eval-local-two-runs-per-cell.md, docs/adr/0012-uncovered-python-target-is-agent-caused.md, docs/adr/0013-project-hooks-use-repo-relative-paths.md, docs/adr/0014-skill-branch-distribution.md, references/survivor-playbook.md, test/eval/tasks/prompt.forced.md, test/eval/tasks/python/prompt.natural.md, test/eval/TRIAGE.md, scripts/mutagate.mjs]
---
A skill plus harness hooks (Claude Code, Codex CLI, OpenCode, Pi) that mutation-tests the code under each test an agent writes and blocks the agent from finishing while the mutation score is below a threshold. It has a hand-run live eval across 4 harnesses and 6 languages, and ADRs that record agent failure modes seen in those evals.

## Items

### 1. idea: judge agent-written tests by whether they catch injected bugs, and feed the surviving mutants back as the reason the agent cannot finish yet
file: `README.md`
> mutagate is for individual developers who let Claude Code or Codex write tests (OpenCode and Pi work too). Every time your agent writes a test, mutagate mutates the code under test in the background and tells the agent which bugs slipped through ("`>=` became `>`; no test noticed"). If the tests catch fewer than 80%, the agent can’t finish yet, for up to two retry rounds by default. Team leads: commit the skill dir and `.mutagate/config.json`, and every clone gets the same gate.

### 2. technique: Stop, SubagentStop and TaskCompleted hooks run a gate that blocks per target only while blocks < maxRounds (default 2), then lets the agent finish with a warning
file: `scripts/mutagate.mjs`
> schema: 1, mode: 'gate', threshold: .8, maxSurvivors: 10, maxRounds: 2, runBudgetSec: 300, gateBudgetSec: 120, gateWaitSec: 60,
file: `scripts/mutagate.mjs`
> async function claimBlock(c, key, once) {
>   if (c.config.mode !== 'gate') return false;
>   return updateState(c, s => {
>     const t = s.targets[key];
>     if (!t || t.blocks >= c.config.maxRounds || once && t[once]) return false;
file: `scripts/mutagate.mjs`
>   if (['Stop', 'SubagentStop', 'TaskCompleted'].includes(event)) {
>     const g = await gate(c, { hook: true });
>     return g.block ? {
>       code: 2, out: { decision: 'block', reason: g.reason }, err: g.reason

### 3. technique: feedback to the agent is capped at 10 deduplicated survivor lines and 1800 characters, with one shared footer telling it to kill survivors with tests, not by weakening code
file: `scripts/mutagate.mjs`
> schema: 1, mode: 'gate', threshold: .8, maxSurvivors: 10, maxRounds: 2, runBudgetSec: 300, gateBudgetSec: 120, gateWaitSec: 60,
file: `scripts/mutagate.mjs`
> const FOOTER = "Kill survivors with tests; don't weaken reachable code to pass, and tell the user about any production change made for the gate. Details: mutagate status. Playbook: references/survivor-playbook.md.";
> // One final footer avoids repeated-message noise.
file: `scripts/mutagate.mjs`
>   for (const [k, n] of [...groups].slice(0, cfg.maxSurvivors)) {
>     const line = n > 1 ? `${k} ×${n}` : k;
>     if ((heading(shown + n) + '\n' + [...lines, line, ...(r.warnings || [])].join('\n') + footer).length > 1800) break;

### 4. technique: errors are classified as agent-caused (failure names the agent's test or edited file, or a red baseline) and block once; infrastructure errors fail open, after 6 of 8 forced runs slipped past with non-compiling tests
file: `docs/adr/0002-agent-caused-errors-block-once.md`
> Concern: The PRD (FR-5.2) says an error result allows with a warning. In M5, 6 of 8 C# forced runs wrote a non-compiling test, and Stop allowed at once.
file: `docs/adr/0002-agent-caused-errors-block-once.md`
> Alternatives: Block on every error; agents get stuck on build races. Never block; agents finish with red tests. Both rejected.
file: `scripts/mutagate.mjs`
>       // Block fixable test failures once; infrastructure errors fail open.
>       // ponytail: once per target per session, never reset, like pendingBlocked.
>       if (hook && r.agent_caused && await claimBlock(c, key, 'errorBlocked')) blocks.push(report(r, c.config));

### 5. technique: agents may only propose waivers; a PreToolUse hook asks or denies edits to the waiver file, and the CLI refuses `--apply` when the session id came from a harness
file: `scripts/mutagate.mjs`
>           permissionDecision: c.harness === 'claude' ? 'ask' : 'deny',
>           permissionDecisionReason: `Waivers require human approval. Proposed: ${proposed}. Edit .mutagate/waivers.json manually.`
file: `scripts/mutagate.mjs`
>       if (args.apply && c.agentSession && !c.config.allowAgentWaivers) throw usageError('--apply is for humans; propose the waiver and let a person apply it or edit .mutagate/waivers.json');
file: `docs/adr/0007-waive-apply-refused-in-agent-sessions.md`
> Concern: Waivers need human approval. The harness file-edit guards do not cover the CLI, so an agent could apply its own waiver.

### 6. idea: a status the agent cannot act on gets misread as success; every non-passing result must carry a reason that tells the agent what to do, and a killed run must never be published as a result
file: `docs/adr/0004-pending-and-final-unscored.md`
> Concern: Agents read "unscored (0/0)" as "no mutants" and stopped (TRIAGE M6-1, M6-2). A run killed by the gate was published as final. The gate blocked on results that needed no action.
file: `docs/adr/0004-pending-and-final-unscored.md`
> Rationale: A reason lets the agent act. A result that cannot change without action must not block. A killed run is not a result.

### 7. instance: recovery advice names the exact next command (a wait long enough for a full-budget run) instead of a small increment, after "+5 s" advice made the agent loop for 30 minutes (unmeasured)
file: `docs/adr/0005-gate-deadline-and-recovery-advice.md`
> Concern: A harness Stop hook must end in bounded time whatever the config. A target clipped by the gate looped on the same advice for 30 minutes (TRIAGE M7-11).
file: `docs/adr/0005-gate-deadline-and-recovery-advice.md`
> Rationale: `--wait` is a deadline, not a sleep, so over-advising costs nothing. The previous "+5 s" advice re-clipped a long C# run many times.
file: `SKILL.md`
> 2. Read the result with `scripts/mutagate check --wait 120`. It reuses finished background results, waits for running ones, and runs anything still stale, so don't start another run with `run --sync`. If it names a longer `--wait`, run exactly that command. `unscored: no mutants to test` means the target has nothing to mutate; nothing more is needed for it.

### 8. instance: session identity comes from the harness, not the agent, so a subagent keeps its own gate and an agent cannot pick a session that escapes the gate (unmeasured)
file: `docs/adr/0009-session-id-precedence.md`
> Rationale: A subagent's `agent_id` keeps its own gate. Harness ids reach the CLI through the environment, so the CLI joins without agent cooperation.
> Alternatives: Let `MUTAGATE_SESSION` win; agents chose their own session and escaped the gate. Rejected.

### 9. finding: the live eval rose from 35 of 48 passing cells (96 runs) to 46 of 48 after a fix pass; a greenfield task passed 29 of 48 cells, with 8 failures being mutagate bugs and 5 the model's broken setup
file: `docs/validation.md`
> Live eval suite (macOS, `test/eval/`, spec `docs/eval_suite_spec.md`): Claude Code 2.1.270 (`claude-sonnet-5`), Codex 0.154.0 (`gpt-5.6-sol`), OpenCode 1.18.30 (DeepSeek V4.1 Flash via OpenRouter) and Pi 0.73.1 (DeepSeek V4 Flash). The first full sweep (M5, `20260914-133532-8be2`, 2026-09-14: 96 runs, 48 cells, 35 passed, 13 failed) passed 16 of 24 harness × language pairs. After its fixes, the second (M6, 2026-09-15: `20260914-222213-610b` plus the Claude Code re-run `20260915-015123-44c9`; 96 runs, 88 passed, 8 failed; 48 cells, 46 passed, 2 failed) passes 23 of 24 pairs in both `natural` and `forced` (`forced` with Stop block → repair → allow); see the README matrix. The greenfield task, where the agent builds the app from an empty repo (`--task greenfield --repeat 1`, `20260915-030858-218f`), passed 29 of 48 cells (Claude Code 7, Codex 10, OpenCode 8, Pi 4 of 12): 8 failures are mutagate bugs, mostly a finished `unscored` result (no mutants, or every mutant errored) reported as "results pending"; 5 are the model's broken setup (no `npm install` or `uv sync`, a project that does not compile), which fails open by design; 3 are eval-suite bugs; 3 hit the deadline. Every task's targets are first validated without a model (`MUTAGATE_FIXTURES=eval-<lang> npm run test:integration`). Records are in `test/evidence/live/`; issues found are triaged with `test/eval/TRIAGE.md`.
file: `docs/adr/0011-live-eval-local-two-runs-per-cell.md`
> Decision: The live eval suite (`npm run eval`, `test/eval/`) runs locally and by hand. There is no spend cap; each run is killed after 30 min. Each cell runs twice. A cell passes when either run passes, and both runs always execute. A passing cell writes `test/evidence/live/<harness>-<lang>-<scenario>.json`. A deterministic test ties every README ✅ to those records. The drift job (`npm run test:drift`) runs locally against payloads the eval recorded with `MUTAGATE_RECORD=1`.
limits: a cell passes when either of 2 runs passes; greenfield ran with --repeat 1; macOS only; one pinned model per harness (claude-sonnet-5, gpt-5.6-sol, DeepSeek V4.1 Flash, DeepSeek V4 Flash); M7 greenfield verdicts "are original checker verdicts, including diagnosed false failures; they have not been relabelled after triage"; the eval measures compatibility, not effectiveness against a run without mutagate.

### 10. finding: adding one sentence asking for Hypothesis property tests was taken up in 3 of 3 runs (0 of 3 baseline) but moved mean mutation score only from 0.989 to 0.991 and took about 1.6x the wall time
file: `docs/validation.md`
> On 2026-10-04, Claude Code 2.1.289 with model `claude-sonnet-5` ran the python task, natural scenario, three times with the baseline prompt (sweep `20261004-153754-ea96`, runs `claude-python-natural-1..3`) and three times with `test/eval/tasks/python/prompt.pbt.md` (sweep `20261004-155257-253d`, runs `claude-python-natural-pbt-1..3`), which adds one sentence asking for Hypothesis `@given` tests alongside example tests. Run dirs are under `test/.cache/eval/<sweepId>/`; the `@given` column counts occurrences in each run's `diff.patch`.
file: `docs/validation.md`
> - Uptake: taken. `@given` appears in 3 of 3 variant runs (8, 6, 9) and in 0 of 3 baseline runs.
> - Timeout signal: false. No run, baseline or variant, has mutants killed by timeout.
> - Mean score: baseline 0.989, pbt 0.991. Mean max-blocks: baseline 0, pbt 0.
> - Recommendation: no engine change.
file: `docs/validation.md`
> All six runs carry one `recovered-error` warning in `anomalies.json` (`mutmut failed (1): failed to collect stats`, superseded by a later scored result for the same target): 4, 5 and 10 such errors in the baseline runs, 8, 21 and 2 in the variant runs. No run crashed and no target is pending. Variant runs took about 1.6x the wall time of baseline runs.
limits: 3 runs per arm; one task (python, natural scenario); Claude Code 2.1.289 with claude-sonnet-5 only; every run carried recovered-error warnings.

### 11. instance: the live eval uses deterministic checks only (no LLM judge), keeps every artifact for bug discovery, and runs each cell twice because the second run's anomalies surface bugs even when the first passes (unmeasured)
file: `docs/eval_suite.md`
> | 5 | Judging | Deterministic checks only. Wiring checks are hard failures; behaviour checks are warnings. No LLM judge. |
file: `docs/adr/0011-live-eval-local-two-runs-per-cell.md`
> Rationale: CI has neither the credentials nor the toolchains. The second run's anomalies feed bug discovery even when the first run passes.

### 12. instance: eval task repos are placed outside the tool's own tree so the agent under test does not inherit the tool's AGENTS.md/CLAUDE.md from an ancestor directory, and user-level skills and config are disabled per harness (unmeasured)
file: `docs/eval_suite.md`
>    `repo/`. The repo stays outside this tree because Claude and Pi load
>    `AGENTS.md`/`CLAUDE.md` from every ancestor dir, and outside the OS temp
>    dir because that does not survive a reboot.
file: `docs/eval_suite.md`
> | Codex 0.154.0 | `codex exec --json --dangerously-bypass-hook-trust --dangerously-bypass-approvals-and-sandbox --ignore-user-config --ignore-rules --ephemeral -m gpt-5.6-sol -c model_reasoning_effort=medium -c 'projects={"<repo>"={trust_level="trusted"}}' -c 'skills.config=[{path="<user SKILL.md>",enabled=false},...]' -C <repo> <prompt>` | Real `~/.codex` for auth, user config ignored. Project trust is passed with `-c` because Codex loads the project `.codex/hooks.json` only for trusted projects, and trust lives in the ignored `config.toml`. Every skill in `~/.codex/skills` and `~/.agents/skills` is disabled by path, since Codex loads those whatever the config says. | process exit |
