---
name: A reviewer given the consuming repo and read-only data caught what it otherwise guessed at
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Over 36 reviews, a model reviewer given the frontend repo caught a $NaN bug in 3 of 3 tries against 0 of 3 without; read-only database access turned guessed data claims into counts.

## Sources
- notes/items/epho-io-blog-code-review-agent-in-ci.md: four pull requests, three arms, three tries; one model, one app, same authors for bugs and skills
- sources/repos/terzioglub__invoices-api.md: the experiment repo behind the post; README results table, 3 runs per cell, model opencode/gpt-6.1-sol held fixed; logic bugs were caught 3/3 by every arm

## History
- 2026-11-17 b72: created from the epho CI review post
- 2026-11-18 b159: Sources line from the invoices-api experiment repo; statement unchanged
