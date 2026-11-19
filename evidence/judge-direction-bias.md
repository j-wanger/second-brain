---
name: Model judges lean toward accept or reject, by model
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: vary-what-should-not-matter-to-a-judge, as: evidence+}
---
General models leaned toward rejecting assertions, Codestral toward accepting them; high accuracy on wrong assertions (up to 96%) was partly this bias, so a judge's accept and reject cells must both be measured.

## Sources
- notes/items/arxiv-org-abs-2410-21136.md: Finding 2

## History
- 2026-11-16 b10: created from the LLM-generated oracles paper
- 2026-11-19 b168: moved from independent-verifier to vary-what-should-not-matter-to-a-judge (promotion pass): a lean to accept or reject is unrelated to who made the work; kept on measure-checker-on-a-panel
