---
name: A pull request framed as bug-free collapsed a weaker model's bug detection
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Under strong bug-free framing, one small model's bug detection fell from 97.2% to 3.6%, while a frontier model dropped 6.9 points. Redacting the description recovered 50% of attacked cases; also redacting comments recovered the rest.

## Sources
- notes/items/gh-tillmeier-claude-code-guardrails.md: arXiv 2603.18740 as checked by the note; adversarial framing on mostly weaker models, and neutral intent was not tested

## History
- 2026-11-16 b47: created from the claude-code-guardrails study
