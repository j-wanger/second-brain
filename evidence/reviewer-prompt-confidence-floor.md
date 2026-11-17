---
name: A reviewer prompt with a confidence floor and no hedge words
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A review agent's prompt sets an 80% confidence floor, bans hedge words such as maybe and consider, and orders priority security, then function, then performance, then style.

## Sources
- notes/items/arxiv-org-abs-2411-07091.md: bugbug prompts.py (unmeasured)

## History
- 2026-11-16 b62: created, from the bugbug code behind RevMate; a prompt-side way to cut findings unlikely to be acted on
