---
name: A stronger verifier caught more by rejecting more right answers
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On hard math with a fixed 7B model, a stronger verifier cut wrong answers accepted from 0.42 to 0.05 but rejected 46% of answers against a 39% true error rate, buying recall by over-rejecting.

## Sources
- notes/items/arxiv-org-abs-2609-01345.md: section 5; the over-rejection erased the cascade's cost saving; the note adds that false rejects must be counted beside false accepts
- sources/repos/AltSlate-Labs__cascade-blindspot.md: repo study: the two strong verifiers' blind spots (0.05-0.09) are statistically indistinguishable; n of about 78 wrong answers, n = 200 for escalation; single seed

## History
- 2026-11-16 b13: created from the cheap-verifier cascade paper
- 2026-11-17 b87: refined with the cascade-blindspot repo note; statement unchanged
