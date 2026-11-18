---
name: Stop review rounds by fixed rules
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Continue review rounds only while they produce must-fix work; refuse a mechanism outright once it has failed twice instead of refining it again; stop and ask after five fix commits following the first review.

## Sources
- notes/items/gh-kenryu42-cc-safety-net.md: REVIEW.md; written rules, unmeasured
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: the absence of a mechanism is never a defect; a finding is treated as a class, and from the fifth fix only narrowing or deferral is allowed
- sources/repos/eous__turnstone-memory.md: when unprimed rounds keep finding defects in earlier rounds' fixes, treat it as a design-complexity signal: delete the mechanism or replace an enumerating check with a fail-closed allowlist

## History
- 2026-11-16 b37: created from CC Safety Net
- 2026-11-16 b39: Sources line added from the KiroCrew post
- 2026-11-17 b123: Sources line from the turnstone-memory repo study
