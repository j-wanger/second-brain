---
name: Classify infrastructure failures by name; never score them
aliases: [infra-clean gate, infra error catalog]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Keep one catalog of named harness failure classes (rate limit, lost workspace, missing tool, OOM). Check the grade report and the head of the trajectory log; an infra-failed cell is N/A and rerun, never scored 0. Timeouts count as failures.

## Sources
- notes/items/gh-controllablemodel-swe-skills-bench.md: SWE-Skills-Bench keeps one module of infra classes; a cell with no clean report is N/A and blocks the final result
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench: a dependency-gateway failure updates neither progress nor regression state, and the next observation retries
- notes/items/arxiv-org-abs-2603-02277.md: a passive classifier on stderr patterns meaning execution is unavailable separates a broken sandbox from agent failure; after 5 failing turns one final submit turn
- notes/items/arxiv-org-abs-2607-25398.md: provider or transport errors are rerun, not scored, and an agent-loop error raises so broken runs are not averaged in
- notes/items/gh-anthropics-claude-code-issues-75036.md: stall kills surfaced as a user interruption or a blamed endpoint; name the kill reason

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
- 2026-11-16 b13: Sources line from LoopsBench; statement unchanged
- 2026-11-16 b17: Sources line from SandboxEscapeBench; statement unchanged
- 2026-11-16 b18: Sources line from HANDBOOK.md; statement unchanged
- 2026-11-16 b20: Sources line from the agent stall-watchdog issue
