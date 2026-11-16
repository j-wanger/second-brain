---
name: Audit the tasks a model reliably fails
aliases: [targeted fairness review]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Instead of auditing a whole benchmark, take the tasks the model fails reliably and have several reviewers compare plausible correct implementations against what the tests expect.

## Sources
- notes/items/latent-space-reading-end-swe-bench-verified.md: 138 failed tasks, each reviewed by at least six more engineers; the note's cheap form sends a planted bug no variant catches to one human look
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: the 138 tasks o3 did not consistently solve over 64 runs, about 27.6% of the 500

## History
- 2026-11-16 b9: created from the SWE-bench Verified retirement writeup
- 2026-11-16 b10: Sources line from OpenAI's post; statement unchanged
- 2026-11-16 f-b9: name narrowed from 'every model' to 'a model' and 'defective tests concentrate there' dropped (verifier b9: the source audited only o3's failed tasks, so it cannot show defects concentrate there)
