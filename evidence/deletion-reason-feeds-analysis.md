---
name: Every automated deletion states its reason; review misses fix the analysis
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Each automated deletion carries a human-readable reason the code is dead, and goes to review. A wrong deletion caught in review is fed back into the analysis, where it usually reveals a new source of dynamic use.

## Sources
- notes/items/engineering-fb-com-2023-10-24-developer-tools-automating-dead-code-cleanup.md: Meta's SCARF; some languages auto-merge
- notes/items/yunjeongiya-github-io-posts-035-en.md: silent auto-restore loops hide why the scan was wrong (the case to avoid)

## History
- 2026-11-16 b35: created from Meta's SCARF post
- 2026-11-16 b40: Sources line from the dead-code slash-command post
