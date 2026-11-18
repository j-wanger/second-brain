---
name: Models asked too few questions and stopped after one gap
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
Given a turn that must be code or one question, models asked too few: mean turns ran from 0.24 to 2.22, most below the needed count. With two gaps the best rate of finding both was 0.08; three, near zero.

## Sources
- notes/items/arxiv-org-abs-2607-00711.md: tables 3-4 and figures 6-7; Sonnet 4.5 thinking lowest, Gemini Flash highest

## History
- 2026-11-16 b56: created from ClarifyCodeBench
