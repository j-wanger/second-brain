---
name: A fixed one-line answer format gave no crashes
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
A fixed one-line bracket answer format, RESULT[name]: code, gave zero crashes in the 1,512 rollouts that did not overflow, on 7-14B models.

## Sources
- notes/items/arxiv-org-abs-2609-35692.md: inferred by the note: malformed output is counted with overflow, not reported separately

## History
- 2026-11-17 b81: created from the progressive-disclosure skills report
