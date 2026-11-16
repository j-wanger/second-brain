---
name: Adaptive attacks broke defenses that reported near-zero success
aliases: [static vs adaptive attack success]
kind: finding
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: evidence+}
  - {to: lethal-trifecta, as: evidence+}
---
Two prompting defenses went from 1% attack success under a static attack to over 95% adaptive; one trained defense from 2% reported to 96%; another reached 100%. Prompting defenses kept utility but added no robustness.

## Sources
- notes/items/arxiv-org-abs-2510-09023.md: Section 5 and Appendix G, 12 defenses; numbers recovered from the paper's HTML math

## History
- 2026-11-16 b9: created from The Attacker Moves Second
