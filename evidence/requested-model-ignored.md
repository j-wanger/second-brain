---
name: The requested model can be silently replaced
aliases: [read the model that ran]
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A command-line flag requesting one model was silently ignored: a run requesting haiku executed sonnet. Only the run's usage record showed the model that actually ran.

## Sources
- notes/items/gh-umputun-revmux.md: measured by revmux's authors; they read the model from modelUsage

## History
- 2026-11-16 b8: created from revmux
- 2026-11-19 b169: moved from check-the-scoring-instrument to check-a-setting-by-its-effect (consolidation): a flag with no effect, shown only by the effect in the usage record
