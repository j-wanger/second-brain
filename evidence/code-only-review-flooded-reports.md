---
name: Reviewing code without running the app kept recall but cut precision to 10.6
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A testing agent that only reviewed the code, without interacting with the app, kept bug recall near 36 but its precision fell to 10.6, a flood of speculative reports that a recall-only score would reward.

## Sources
- notes/items/arxiv-org-abs-2609-00081.md: CAT Developer-Side setting; LLM-matched scores

## History
- 2026-11-17 b79: created from the CAT web-app testing benchmark
