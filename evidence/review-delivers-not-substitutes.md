---
name: Review whether a change delivers the behaviour or only a rule describing it
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
After an agent writes harness changes, a second call checks them against the request and says whether the files deliver the behaviour or a substitute such as a rule describing it; short answers go back, up to 3 tries.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/beta/reefine/README.md and answer.py; the kept answer is the delivering one with the fewest uncovered points (unmeasured)

## History
- 2026-11-17 b95: created from the Reef repo study
