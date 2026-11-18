---
name: A model with reasoning on spent its whole 65,536-token budget on every PR
kind: finding
attached_to:
  - {to: thinking-can-eat-the-reply-cap, as: evidence+}
---
As a single-call reviewer, one model with reasoning on spent its whole 65,536-token budget thinking on every real PR tried; another did so seven calls in a row on one PR, then finished in one call on a later pass.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: docs/LESSONS.md; anecdotal, number of PRs tried not stated; the authors also saw one review loop to 538 findings, 359 with one title, and advise a hard output cap and time limit

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study
