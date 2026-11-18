---
name: Affected tests after each edit, the whole suite before finishing
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Tell the agent to run only the tests its change affects after each edit, and the whole suite once before it finishes, so selection speeds the loop but never decides done.

## Sources
- notes/items/vitest-dev-config-experimental.md: Vitest's two-line AGENTS.md snippet for --since-last-run
- notes/items/gh-k9i-0-ccpocket.md: agents run the tests matching the change, the full suite only for shared-base changes; it works because CI runs everything on each pull request
- sources/repos/AlexITC__expense-tracker.md: implement.sc tells the coder to run targeted specs per task; the full suite runs once after reviews converge, in the fixer session
- sources/repos/vitest-dev__vitest.md: affected-tests recipe: --since-last-run reruns tests whose recorded files changed by mtime, so it works without Git in a worktree; run the whole suite once before finishing (unmeasured)

## History
- 2026-11-16 b40: created from the Vitest experimental config docs
- 2026-11-16 b45: Sources line from the CC Pocket study
- 2026-11-16 b50: Sources line from TestPrune; statement unchanged
- 2026-11-16 f-b50: TestPrune Sources line removed (verifier b50, log 7479): its selection decided done
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-18 b162: Sources line from the Vitest repo study; statement unchanged
