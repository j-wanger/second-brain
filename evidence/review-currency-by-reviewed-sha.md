---
name: "Judge a review current by the commit it names, not the comment"
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Decide whether a bot review is current by parsing the reviewed commit from its comment and comparing it with the head, never by the comment's identity or timestamp, since the bot edits one comment in place.

## Sources
- sources/repos/prime-radiant-inc__shepherd-pr.md: github.py review parsing marks passed, current or stale by same_commit(head, reviewed); unmeasured

## History
- 2026-11-18 b149: created from the shepherd-pr repo study
