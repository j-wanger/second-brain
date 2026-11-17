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
- notes/items/arxiv-org-abs-2510-18270.md: TestPrune makes a run of the selected tests mandatory before any edit and after the patch; CI stays the gate (unmeasured)

## History
- 2026-11-16 b40: created from the Vitest experimental config docs
- 2026-11-16 b45: Sources line from the CC Pocket study
- 2026-11-16 b50: Sources line from TestPrune; statement unchanged
