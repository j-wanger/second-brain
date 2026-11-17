---
name: Tune a model evaluator where its verdicts diverge from a person's
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Tune a model evaluator in a loop: read its logs, find where its judgment diverged from a person's, edit its prompt, repeat.

## Sources
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: the post calls tuning a standalone skeptical evaluator far more tractable than making a generator self-critical (author's experience, unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's harness-design post
