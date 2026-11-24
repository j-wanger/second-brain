---
name: In a coding-agent pilot, explicit delegation contracts raised evidence sufficiency at a token and time cost
kind: finding
attached_to:
  - {to: explicit-delegation-contract, as: evidence+}
---
In 64 coding-agent runs across two model tiers, explicit contracts left task outcomes unchanged (saturated) but improved evidence sufficiency in 22 of 30 paired comparisons, worsening none, at +13% agent tokens and +38% wall-clock time.

## Sources
- sources/web/arxiv-2606-17099.md: pilot on ten small well-specified tasks in one repository; all reviews by LLM reviewers, not people; the effect was larger for the weaker model tier; p-values treated as descriptive

## History
- 2026-11-24 b187: created; evidence+ on the technique explicit-delegation-contract
