---
name: Automated deletions at scale still let wrong ones through
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Automated dead-code deletion removed over 100M lines in over 370k changes in five years, and some wrong deletions still reached production. Engineers review the changes, but some languages auto-merge.

## Sources
- notes/items/engineering-fb-com-2023-10-24-developer-tools-automating-dead-code-cleanup.md: Meta's SCARF; no count of wrong deletions given

## History
- 2026-11-16 b35: created from Meta's SCARF post
- 2026-11-16 f-b35: 'each change reviewed by engineers' and the 'Reviewed' framing dropped (verifier b35, log 4825): the post says some languages auto-merge, so the wrong deletions may not have been reviewed; slug kept
