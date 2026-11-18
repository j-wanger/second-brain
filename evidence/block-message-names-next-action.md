---
name: Every block message names its rule, a safer form and a next action
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Each deny from a guard carries a rule id, a reason naming the safer form, and one of five intents (hard stop, use alternative, scope down, manual only, stop and explain), each mapped to a fixed next-action footer.

## Sources
- notes/items/gh-kenryu42-cc-safety-net.md: src/core/denial.ts; fewer blind retries after a block is inferred, unmeasured
- sources/repos/kenryu42__cc-safety-net.md: denial.ts footers per intent (stop and report, use the safer alternative, narrow the target); command excerpts redacted and cut at 200 characters

## History
- 2026-11-16 b37: created from CC Safety Net
- 2026-11-18 b135: Sources line from the cc-safety-net repo study; statement unchanged
