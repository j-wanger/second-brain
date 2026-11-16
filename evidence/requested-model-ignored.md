---
name: The requested model can be silently replaced
aliases: [read the model that ran]
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
A command-line flag requesting one model was silently ignored: a run requesting haiku executed sonnet. Only the run's usage record showed the model that actually ran.

## Sources
- notes/items/gh-umputun-revmux.md: measured by revmux's authors; they read the model from modelUsage

## History
- 2026-11-16 b8: created from revmux
