---
name: "The best model PR reviewer reached about a fifth F1, mostly lost to precision"
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
On 500 changed PRs from 12 Python repos, the best LLM reviewer (PR-Review with Gemini-2.5-Pro) reached F1 19.4%, with low precision driving most of the gap.

## Sources
- notes/items/arxiv-org-abs-2509-01494.md: RQ2; Python only, Gemini-heavy

## History
- 2026-11-16 b55: created, from the SWR-Bench paper note
