---
name: Pruning correct but ignored review rules raised the acted-on rate
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Human reviewers scored 35-46% Outdated Rate; an LLM reviewer rose from about 15% to 26.7% over 18 weeks, lifted by pruning rules from week 14, such as magic-number comments (20.6% of all comments, 18.9% outdated).

## Sources
- notes/items/arxiv-org-abs-2501-15134.md: BitsAI-CR Fig 7 and Sec 3.5.3; no control group, any edit counts

## History
- 2026-11-16 b32: created from BitsAI-CR
