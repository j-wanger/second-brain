---
name: A diff-only reviewer with a clean context reported bugs on most PRs
aliases: [backward reasoning review]
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A reviewer that starts with a clean context, reads only the diff and reasons backward without the spec was reported to catch about 2 bugs per PR, about 58% of them severe.

## Sources
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: vendor numbers from the 2026 follow-up, self-reported and unverified; no comparison arm
- notes/items/cognition-com-blog-multi-agents-working.md: the follow-up post itself; Devin Review on Devin-written PRs, method, false-positive rate and sample size not given

## History
- 2026-11-16 b9: created from Cognition's multi-agent posts
- 2026-11-16 b52: Sources line from Cognition's multi-agents-working post
