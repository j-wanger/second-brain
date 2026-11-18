---
name: A per-edit hook caught reviews an instruction file missed, with more false alarms
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
For a cautious persona, a hook-enforced edit gate had recall 1.00 with 2 false positives; an agent with the rules in its instruction file had 0.50. For a permissive persona, the gate made 4 false positives, the agent 0.

## Sources
- notes/items/arxiv-org-abs-2605-11495.md: Hedwig demo paper; 2 tasks, 11 writes, one run each; the gate was seeded with 60 synthetic decisions, the baseline cold; a model judge was the oracle; the authors call it illustrative
- sources/repos/tanjalshukla__HedwigCLI.md: repo SPEC.md restates the pilot (2 tasks, 11 ops): 4/4 cautious-developer check-ins against 2/4 for agent plus rules and 0/4 baseline

## History
- 2026-11-17 b71: created from the Hedwig paper
- 2026-11-18 b158: Sources line from the HedwigCLI repo study; statement unchanged
