---
name: A separate reviewer beats self-check prompts and gates
aliases: [verification layers, critic vs completion gate]
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence-}
---
Across 17 verification designs, a separate critic in fresh context gained 5.9-9.5 points at 1.0-1.25x cost. Prompt instructions and reminders gained 1-5; generic self-check gates at completion gained 4-6 at 1.5-1.8x. Extra rounds added about 3 points.

## Sources
- notes/items/arxiv-org-abs-2610-34577.md: Rethinking Verification in Agent Harnesses, Tables 2-3 and Section 5.4, Terminal-Bench and SWE-bench subsets; small task sets, no intervals shown

## History
- 2026-11-16 b4: created from Rethinking Verification in Agent Harnesses
