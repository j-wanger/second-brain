---
name: Rerun a failing test to confirm it still fails before a repair agent starts
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Before starting a repair agent on a reported test failure, rerun the test to confirm it still fails, so flaky or already-fixed tests never reach the agent.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: the authors' deterministic fix after reviewer feedback

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
- 2026-11-16 b65: Sources line from the silent semantic failures preprint
- 2026-11-17 f-b65: Sources line removed (verifier b65, log 10013): the line was the note's plan for the project's builder (fix brief, builder refusal), already in the applies line; the measured support is agents-edit-already-fixed-code
