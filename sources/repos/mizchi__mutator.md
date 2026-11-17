---
repo: mizchi__mutator
url: https://github.com/mizchi/mutator
commit: 025870640d46e93e97285d67e4c265074cf8b295
studied: 2026-11-16
files_read: [README.md, docs/benchmark.md, docs/design.md, packages/cli/skills/mutation-test-loop/SKILL.md, packages/cli/src/agent-report.ts, packages/cli/src/cli.ts, packages/cli/src/run.ts]
---
A diff-driven mutation-testing tool for TypeScript/JavaScript (Vitest, experimentally Jest and Playwright) with an agent-facing JSON reporter and shipped agent skills that drive a coding agent to close the test gaps a change leaves.

## Items

### 1. idea: Give a test-writing agent detected mutants as the target, not coverage: a test that runs code without asserting kills nothing
file: `packages/cli/skills/mutation-test-loop/SKILL.md`
> mutator reports each mutant the tests miss, together with where the tests stopped short. This skill works through those gaps for the current change: write a test, re-check that mutant, and repeat. The target is detected mutants, not coverage: a test that runs code without asserting anything kills nothing.

### 2. technique: Agent reporter emits one JSON record per undetected mutant with enclosing function (cut to 40 lines each side past 80), up to 10 covering tests, and a fix hint per gap kind
file: `packages/cli/src/agent-report.ts`
> /** Scopes longer than this many lines are cut to CONTEXT lines on each side of the mutant. */
> const MAX_SCOPE_LINES = 80;
> const CONTEXT = 40;
> /** Covering tests listed per mutant; the rest are only counted. */
> const MAX_TESTS = 10;
file: `packages/cli/src/agent-report.ts`
>   notReached: 'No test executes this code: add a test case that reaches it.',

### 3. finding: Fresh agent following the loop skill closed all gaps on 2 commits (defu 17: 16 killed, 1 accepted; pathe 10: 6 killed, 4 accepted); uncapped coveredBy was 86% of pathe's output
file: `docs/benchmark.md`
> | defu 4111333 "only merge plain objects" | 17 (16 not detected, 1 not infected) | 16 | 1 | 0 | 16 keys, 1.49 s |
> | pathe a8b4840 "fast-path normalized paths" | 10 (8 not detected, 2 not infected) | 6 | 4 | 0 | 6 keys, 1.52 s |
file: `docs/benchmark.md`
>   - The agent JSON caps `coveredBy` at 10 tests, with those naming the function first. Uncapped, it had made up 86% of pathe's output (298 tests per gap).
file: `docs/benchmark.md`
>   - A later check found no accepted mutant that a test could kill.
limits: two past commits, one fresh agent run each; model not stated; the skill was changed after the trial (skipped-test warning, unknown-key exit, coveredBy cap).

### 4. technique: Re-checking a selection with an unknown key exits 1 with a warning instead of reporting an empty, perfect selection to the agent
file: `packages/cli/src/cli.ts`
>   if (report.unknownKeys) {
>     console.error(`--only: no mutant with key ${report.unknownKeys.join(', ')}`);
>     await exit(1);
>   }
file: `docs/benchmark.md`
>   - `--only` with an unknown key exits 1 instead of reporting an empty, perfect selection.

### 5. instance: Agent test-writing rules: assert caller-observable behaviour, don't change code under test, never let code under test choose what a test deletes, record equivalent mutants with a reviewed reason (unmeasured)
file: `packages/cli/skills/mutation-test-loop/SKILL.md`
> - **Do not change the code under test** to kill a mutant, unless it has a real bug. If you find one, say so and stop for confirmation.
> - **Never let the code under test decide what a test destroys.** Under a mutant it may return anything: a test that kills the pids or deletes the paths a function returns can kill or delete the wrong ones. Act only on the processes and files the test itself created.
file: `packages/cli/skills/mutation-test-loop/SKILL.md`
> This writes to `mutator.accepted.json`, together with where the mutant is (`file:line:col original -> replacement`). The file is committed and reviewed like code. `accept` does not check that the mutant is undetected: accept only keys from `gaps`. Once the file exists, later runs list in `acceptance.killed` the accepted mutants that a test detects now, and in `acceptance.stale` the entries whose mutant no longer exists. Remove both kinds from the file. Give a specific reason. If you are not sure the mutant is equivalent, leave it and say so in the summary rather than accepting it.

### 6. finding: Of 52 undetected mutants on changed lines in 21 commits, 40 (77%) were real test gaps and 0 wrong verdicts; diff-only reporting cut one run from 1104 s to 105 s
file: `docs/benchmark.md`
> | **total** | 21 | 52 | **40 (77%)** | 10 | 2 | 0 |
file: `docs/benchmark.md`
> | `eeac0ef9` | 1104 s, 493 mutants run | 105 s, 4 run | 162 → 1 |
file: `docs/benchmark.md`
> Compared with uneffect (5 real gaps out of 14), the small libraries' survivors are far more often worth a test, because their changes are plain input/output functions with few redundant guards or report strings.
limits: five small TypeScript libraries, 4-5 commits each, verdicts by hand; uneffect trial had 5 real gaps of 14 and a setup mistake (18 mutants killed by tests outside the CI tier).

### 7. finding: Removal survivors as "may be unnecessary" code: of 62 candidates only 8 (13%) could go, 38 (61%) were test gaps; the report is a question, not a verdict
file: `docs/benchmark.md`
> | total | 123 | 62 | 12 | **8 (13%)** | **38 (61%)** | **16 (26%)** |
file: `docs/benchmark.md`
> - **The report is a question, not a verdict.** One candidate in eight was code that could go. Deleting by the list alone would have removed 38 real behaviours. This is why the candidates stay in the gap groups of the summary and the report does not change the score.
limits: scule and ufo only, one run each, candidates classified by reading the code.
