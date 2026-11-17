---
name: A bot that re-reviewed on every fix repeated itself
kind: finding
attached_to:
  - {to: count-feedback-rounds, as: evidence+}
---
In one company's use of an LLM review bot, each fix set off a new bot review, and the later comments were often redundant.

## Sources
- notes/items/arxiv-org-abs-2412-18531.md: Beko case study, Section IV; observed, not counted

## History
- 2026-11-17 b83: created from the Beko review-bot case study
