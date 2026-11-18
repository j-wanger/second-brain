---
name: Demand more confidence for the costlier wrong answer
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Send a workflow judgment to a cheap classifier first, and to a model judge only below a confidence threshold set per answer: skipping a planning stage needs 0.9, running it 0.7. Any failure resolves to the costlier but safe side.

## Sources
- sources/repos/nirecom__agents.md: hooks/lib/jev/registry.js, docs/architecture/jev.md (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
