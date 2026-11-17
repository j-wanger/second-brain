---
name: Higher effort did not raise a raw code reviewer's score
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Raw single-call code review, 50 PRs: one model at low, default and xhigh effort scored F2 62.1, 61.9, 60.4, one tie group, as precision fell 46, 40, 33 and cost rose; a smaller model at low scored 64.4 at $0.14.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: reports/full-r123; cost per PR $0.28, $0.32, $0.48, median time 11 s, 28 s, 101 s; public PRs possibly in training data, incomplete goldens, and a tool-using reviewer may respond to effort differently (inferred)
- conflicts with: cheap-reviewer-tier-below-self-review

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
- 2026-11-16 b65: conflicts-with line to cheap-reviewer-tier-below-self-review (a smaller reviewer did as well here, worse there)
