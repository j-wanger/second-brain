---
name: The judge names signals; code maps them to a model tier
kind: technique
attached_to:
  - {to: judgment-only-narrows-the-guard, as: technique}
---
Let a complexity judge emit only signal IDs, never a level. Code maps the signal set to a model tier per stage, computes countable signals itself and routes any unknown output to the high tier.

## Sources
- sources/repos/nirecom__agents.md: skills/_shared/judge-task-complexity.md, agents/complexity-judge.md (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
