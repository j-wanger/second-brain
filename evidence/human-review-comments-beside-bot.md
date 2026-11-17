---
status: dropped
dropped_why: "verifier b83, log 12731: the overall change (0.31 to 0.28) was not significant and the source says not to cite it as complacency evidence; it neither supports review-only-the-anomalies nor tests its mechanism"
name: Human review comments held overall beside a bot, but fell in one project
kind: finding
attached_to:
  - {to: review-only-the-anomalies, as: evidence+}
---
Beside an LLM review bot averaging 3.65 comments per pull request, human comments went from 0.31 to 0.28 (not significant), but in one project fell from 0.37 to 0.08, a hint of reviewers leaving issues to the bot.

## Sources
- notes/items/arxiv-org-abs-2412-18531.md: Beko case study, Section IV and RQ4; complacency rests on one survey quote and an untested correlation in one project

## History
- 2026-11-17 b83: created from the Beko review-bot case study
- 2026-11-17 f-b83: dropped (verifier b83, log 12731): the overall change was not significant, the source warns against citing it as complacency evidence, and review-only-the-anomalies' mechanism (many cheap similar changes) was not what was observed; lint allows no unattached finding
