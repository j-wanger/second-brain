---
name: Stop review rounds by fixed rules
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Continue review rounds only while they produce must-fix work; refuse a mechanism outright once it has failed twice instead of refining it again; stop and ask after five fix commits following the first review.

## Sources
- notes/items/gh-kenryu42-cc-safety-net.md: REVIEW.md; written rules, unmeasured

## History
- 2026-11-16 b37: created from CC Safety Net
