---
name: Tell a model refusal apart from setup drift by the run's shape
kind: technique
attached_to:
  - {to: replay-diff-regression-noise-or-drift, as: technique}
---
Count a failing eval run as a likely refusal, not setup drift, when it took at most one turn, made no tool calls, gave a short reply and scored below baseline, on a case whose baseline runs do use tools.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: tools/eval-diff.mjs; the short-reply test keeps a full answer that skipped the setup counted as drift (unmeasured)

## History
- 2026-11-17 b133: created from the config-drift-checker repo study
