---
name: Under half of a deployed reviewer's comments led to a change
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A deployed code reviewer commented on 36% of agent-generated pull requests; 46% of those comments led to a code change, against 53% on human pull requests, over 100k external pull requests a day.

## Sources
- notes/items/alignment-openai-com-scaling-code-verification.md: OpenAI's Codex reviewer post, October 2025 deployment figures

## History
- 2026-11-16 b32: created from OpenAI's code-verification post
