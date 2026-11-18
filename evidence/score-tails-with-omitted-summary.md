---
name: Show the score tails and summarize the omitted middle
status: dropped
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When an evaluator returns more than 16 per-example results, prompt with only the 8 lowest and 8 highest, state how many middle examples were omitted with their min, mean and max, and give the path to the full record.

## Sources
- sources/repos/twaldin__hone.md: optimizer/assets/context.ts; per-example feedback is also cut at 4000 characters; read, not run

## History
- 2026-11-18 b161: created from the hone repo note
- 2026-11-18 f-b161: dropped (verifier b161, log 21362): edit-ledger-for-proposer's notes/items/gh-twaldin-hone.md Sources line already holds the 8-low and 8-high tails and the full-record pointer from this repository; a second study of one repository is not a second source
