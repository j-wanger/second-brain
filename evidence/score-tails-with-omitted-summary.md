---
name: Show the score tails and summarize the omitted middle
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When an evaluator returns more than 16 per-example results, prompt with only the 8 lowest and 8 highest, state how many middle examples were omitted with their min, mean and max, and give the path to the full record.

## Sources
- sources/repos/twaldin__hone.md: optimizer/assets/context.ts; per-example feedback is also cut at 4000 characters; read, not run

## History
- 2026-11-18 b161: created from the hone repo note
