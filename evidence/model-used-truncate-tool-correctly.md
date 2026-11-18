---
name: A model called a context-truncate tool correctly in most samples
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
GPT-5.4 called a context_truncate tool correctly in 93/100 samples; given one useless 500k-token output, it cut only that output.

## Sources
- notes/items/arxiv-org-abs-2606-19380.md: ABLATIONS.md in the ClayBuddy repo

## History
- 2026-11-17 b73: created from ClayBuddy; the model can run its own context edit
- 2026-11-18 b135: Sources line from the ClayBuddy repo study; statement unchanged
- 2026-11-18 f-b135: kenneth-ge__claybuddy line removed (verifier b135, log 18573): the paper-note line already cites ABLATIONS.md for this 93/100 result
