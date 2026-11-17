---
name: A deterministic violation trace beat a model critic on compliance, input and time
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: feedback-names-the-failure, as: evidence+}
---
Fed back after each attempt, a model critic left 50.3% of patches clean against 67.0% with no feedback; deterministic violation traces used 6.3k against 19.5k characters of input and 28 s against 134 s.

## Sources
- notes/items/arxiv-org-abs-2603-00822.md: single study; the compliance headline is partly circular

## History
- 2026-11-16 b41: created from the ContextCov paper
- 2026-11-16 b48: Sources line added from OpenHands' verification-stack post
- 2026-11-16 f-b48: Sources line from openhands-dev-blog-20260506 removed (verifier b48, log 7148): the figure is the note author's earlier run citing the ContextCov paper already listed
