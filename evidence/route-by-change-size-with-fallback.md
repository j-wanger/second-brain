---
name: Route small changes to a cheaper model, with a fallback chain
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Ordered rules send a change below a size limit, measured in hunks, files or patch characters rather than tokens, to a cheaper model; API errors and timeouts fall through a configured model list in order.

## Sources
- sources/repos/The-PR-Agent__pr-agent.md: model_routing.py and pr_processing.py; size from the provider's diff, so independent of any tokenizer; unmeasured

## History
- 2026-11-17 b106: created from the PR-Agent repo study
