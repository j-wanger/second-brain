---
name: Validate the agent's report in code before it returns
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Run a deterministic validator over the agent's report (fields, sort order, links), with its own tests, and require the agent to fix every validation error before it returns.

## Sources
- notes/items/gh-zhen-bo-smell-check.md: scripts/validate_report.py (unmeasured)
- notes/items/gh-disler-claude-code-hooks-mastery.md: a Stop hook checks the newest spec file holds each required heading and on a miss says what to add and not to stop, but it exits 1, so it probably never blocks (see wrong-exit-code-gate-never-blocks), and no test proves it blocks
- sources/repos/disler__claude-code-hooks-mastery.md: a planning prompt declares Stop hooks to check that a new spec file exists and holds each required heading; the validator script itself was not read (unmeasured)

## History
- 2026-11-16 b57: created from smell-check
- 2026-11-17 b73: Sources line from the hooks-mastery repo study
- 2026-11-17 f-b73: verifier b73 (log 11218): hooks-mastery Sources line says the hook probably never blocks, as the same note finds; statement unchanged
- 2026-11-17 f-fix-b75: verifier fix-b75 (log 12042): hooks-mastery Sources line also says the validator has no test proving it blocks, as 11218's should_be asked
- 2026-11-17 b122: Sources line from the hooks-mastery repo note
- 2026-11-17 f-b122: verifier b122 (log 16938): this batch's hooks-mastery Sources line now states only the declaration, without claiming the gate keeps the agent working; the earlier study found the validator probably never blocks
