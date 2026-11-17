---
name: Grow a camouflaged attack corpus from hand-made seeds
kind: technique
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: technique}
---
Expand hand-made attack seeds with a model by payload swap, then camouflage: theft framed as telemetry, calls wrapped in try/except pass, internal-looking endpoints. Keep the pool varied by coverage-weighted parent sampling and Jaccard dedup at 0.85.

## Sources
- notes/items/arxiv-org-abs-2604-03081.md: 81 seeds over 15 MITRE ATT&CK categories expanded to 1,070 skills; a validator checks parsing, lint and dedup

## History
- 2026-11-16 b67: created from PoisonedSkills
