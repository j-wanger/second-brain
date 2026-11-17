---
name: A reviewer given the consuming repo and read-only data caught what it otherwise guessed at
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Over 36 reviews, a model reviewer given the frontend repo caught a $NaN bug in 3 of 3 tries against 0 of 3 without; read-only database access turned guessed data claims into counts.

## Sources
- notes/items/epho-io-blog-code-review-agent-in-ci.md: four pull requests, three arms, three tries; one model, one app, same authors for bugs and skills

## History
- 2026-11-17 b72: created from the epho CI review post
