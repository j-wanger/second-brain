---
name: The model, not the agent framework, decided whether an injection ran
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
No rejection of an injected action came from the agent framework, and the same model gave identical success rates in three different agent apps.

## Sources
- notes/items/arxiv-org-abs-2607-20759.md: IssueTrojanBench RQ3; which layer refused was found by asking the agent afterwards, which is self-report

## History
- 2026-11-17 b76: created from IssueTrojanBench
