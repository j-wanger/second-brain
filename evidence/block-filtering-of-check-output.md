---
name: Block the agent from filtering check output
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
A hook refuses commands that pipe check output into head, tail or grep, so the agent cannot cut away the failing lines it needs to see.

## Sources
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: the hook is in the repo but not wired in the committed settings; no measurement
- notes/items/gh-humanlayer-humanlayer.md: block-test-output-filtering.sh refuses piping test or typecheck output into head, grep or tail, exit 2 with a reason

## History
- 2026-11-16 b48: created from HumanLayer's CLAUDE.md post
- 2026-11-16 b57: Sources line from HumanLayer RPI
- 2026-11-17 b131: Sources line from the HumanLayer monorepo study
- 2026-11-18 f-b131: humanlayer__humanlayer line removed (verifier b131, log 18154): same hook of the same repository cited twice; the extra filters are not in the statement
