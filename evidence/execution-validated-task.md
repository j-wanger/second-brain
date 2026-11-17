---
name: Admit a mined task only if its tests separate old from new code
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Run a candidate task's tests on old and new commits; reject it if any test passing on old fails on new, if the test sets differ, or if nothing improved. Fail-to-pass tests become hidden targets; all other results are frozen.

## Sources
- notes/items/gh-r2e-gym-r2e-gym.md: commit-mining filter in one environment generator; read, not run
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench keeps an LLM-written install recipe only if tests fail before the patch and pass after; it diffs the PR head commit, not the merge commit, and drops deleted test files
- notes/items/gh-swe-gym-swe-gym.md: SWE-Gym reuses SWE-Bench validation: the human patch must make the issue's tests pass, fail-to-pass tests must flip and pass-to-pass stay green; 2,438 of 64,689 mined instances kept (grader inferred, no grader code in the repo)
- notes/items/gh-multi-swe-bench-multi-swe-bench.md: Report.check() over base, test-patch and fix runs: the fix run reports tests, no pass-to-fail, at least one not-passing to passing, and no pass-vanish-then-fail pattern

## History
- 2026-11-16 b14: created from R2E-Gym
- 2026-11-16 f-b14: moved from measure-checker-on-a-panel to independent-verifier, beside test-admission-gate (verifier b14: a one-old/one-new check is what measure-checker-on-a-panel calls overrating, so filing it as that idea's technique inverts the idea)
- 2026-11-16 b16: Sources line from SWE-rebench; statement unchanged
- 2026-11-16 b24: gained a Sources line from SWE-Gym
- 2026-11-17 b68: Sources line from Multi-SWE-bench
