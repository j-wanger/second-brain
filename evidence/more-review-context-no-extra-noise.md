---
name: More reviewer context did not add noise on a clean change
kind: finding
attached_to:
  - {to: diff-only-review-misses-outside-knowledge, as: evidence-}
---
On a clean pull request with no planted problem, reviewers given only the prompt, plus repo and database access, or plus team skills each left the same single small note in every run.

## Sources
- sources/repos/terzioglub__invoices-api.md: one clean PR, 3 runs per arm, one model, one small app; median review took about 3 minutes (1.8 to 4.9)

## History
- 2026-11-18 b159: created from the invoices-api experiment repo
- 2026-11-18 f-b159: verifier b159 (log 21164): re-attached as evidence- (was evidence+): no added noise on a clean PR does not show a diff-only reviewer missing outside knowledge, and it limits the idea's clause that adding raw file content can lower review scores
