---
name: Refuse a submit until a set share of the budget is used
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
To counter premature submission, the submit tool returns an error until the agent has used a set fraction of its token budget, by default 0.5.

## Sources
- sources/repos/METR__inspect-agents.md: gated_submit_token_fraction in agents.py and tools.py; unmeasured

## History
- 2026-11-17 b98: created from the METR inspect-agents repo study
