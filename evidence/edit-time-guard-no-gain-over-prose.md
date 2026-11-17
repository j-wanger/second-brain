---
name: An enforcing guard did not beat the same rules as prose
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
  - {to: cost-beside-accuracy, as: evidence+}
---
In a pre-registered A/B of 1,920 runs per level on a 10-rule fixture, a guard enforcing rules at tool calls against the rules as prose: success +0.00 and −0.13 points, violation ratio 0.86 and 1.83, cost 1.32x and 1.98x.

## Sources
- notes/items/gh-devmortimer-pi-warden.md: offline and judged guard levels against prose in AGENTS.md; the author's thesis refuted at both levels
- conflicts with: checks-beat-prompt-and-critic
- conflicts with: supervisor-cut-rule-breaks

## History
- 2026-11-16 b36: created from pi-warden
- 2026-11-16 b41: conflicts line added: the ContextCov paper found executable checks beat prompt-only rules
- 2026-11-17 b91: conflicts line added for supervisor-cut-rule-breaks from the same repository's README
