---
name: Prompt-injection detectors were bypassed and cost utility
aliases: [detector stacking]
kind: finding
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: evidence+}
  - {to: lethal-trifecta, as: evidence+}
---
Adaptive attacks bypassed three injection detectors over 90% of the time and a fourth 71%; stacking detectors did not help, winning triggers often looked harmless, and every detector clearly cut utility.

## Sources
- notes/items/arxiv-org-abs-2510-09023.md: Section 5 and Appendix G; a winning trigger was a fake company policy note

## History
- 2026-11-16 b9: created from The Attacker Moves Second
