---
name: A same-model read-only explorer raised resolve rate and cut tokens
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
GPT-5.4 delegating exploration to itself in a separate read-only conversation that returns only path:line citations rose from 46.0 to 51.5 on SWE-bench Pro; SWE-QA tokens fell 60.3%. Confounded with strict read rules; no repeat runs.

## Sources
- notes/items/arxiv-org-abs-2606-14066.md: FastContext Table 1, same-model explorer row; the w/o-Explore prompt is not printed; paper withdrawn

## History
- 2026-11-17 b75: created from FastContext
