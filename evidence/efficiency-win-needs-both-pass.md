---
name: An efficiency win needs both arms to pass
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Count an efficiency win only when both arms pass and the candidate saves at least 20% of tokens or time with the other no more than 10% worse; fewer steps or a shorter prompt alone never wins.

## Sources
- notes/items/gh-icyaaaww-dsh-soul.md: src/validation.js adoption rule
- sources/repos/icyaaaww__dsh-soul.md: src/validation.js classifyPair and README rules 4 and 5; no token usage means no efficiency win, timings under 1 s not trusted

## History
- 2026-11-16 b21: created from dsh-soul
- 2026-11-17 b132: Sources line added from the dsh-soul repository note
