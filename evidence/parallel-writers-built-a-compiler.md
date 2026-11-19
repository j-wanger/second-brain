---
name: Sixteen parallel writing agents built a compiler
kind: finding
attached_to:
  - {to: single-writer-agents, as: evidence-}
---
Sixteen agents writing in parallel to one repository, each claiming a task by committing a lock file, built a C compiler in about 2,000 sessions for under $20,000; they overwrote each other when all hit one kernel bug.

## Sources
- notes/items/anthropic-com-engineering-building-c-compiler.md: vendor post; the fix for the shared bug split failures against GCC so agents fixed different files; a CI gate came late; harness and tests not published

## History
- 2026-11-18 f-assess: created (assessment item 6): the idea's bound line holds a measured run where parallel writers finished one large task once the work was split, conflicting only on a shared bug
