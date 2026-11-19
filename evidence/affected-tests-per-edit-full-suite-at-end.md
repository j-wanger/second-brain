---
name: Affected tests after each edit, the whole suite before finishing
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
  - {to: validate-test-selection-against-full-suite, as: technique}
---
Tell the agent to run only the tests its change affects after each edit, and the whole suite once before it finishes, so selection speeds the loop but never decides done.

## Sources
- notes/items/vitest-dev-config-experimental.md: Vitest's two-line AGENTS.md snippet for --since-last-run
- notes/items/gh-k9i-0-ccpocket.md: agents run the tests matching the change, the full suite only for shared-base changes; it works because CI runs everything on each pull request
- sources/repos/AlexITC__expense-tracker.md: implement.sc tells the coder to run targeted specs per task; the full suite runs once after reviews converge, in the fixer session

## History
- 2026-11-16 b40: created from the Vitest experimental config docs
- 2026-11-16 b45: Sources line from the CC Pocket study
- 2026-11-16 b50: Sources line from TestPrune; statement unchanged
- 2026-11-16 f-b50: TestPrune Sources line removed (verifier b50, log 7479): its selection decided done
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-18 b162: Sources line from the Vitest repo study; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21521): sources/repos/vitest-dev__vitest.md line removed: the item was created from Vitest's own docs for the same --since-last-run snippet; the docs and the repository are one source; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
- 2026-11-19 b170: also attached to validate-test-selection-against-full-suite as technique (consolidation): member of the new idea validate-test-selection-against-full-suite: selection speeds the loop, the whole suite decides done (rule 6 equivalent of local-selection-orders-ci-decides); it stays on refine-to-green-overfits
