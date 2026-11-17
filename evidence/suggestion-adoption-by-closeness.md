---
name: Count a review suggestion adopted only if a later edit moves toward it
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Count a code suggestion adopted when a later commit in the same pull request edits the same line and the result is closer to the suggestion than to the original by term similarity, survives unreverted, and the pull request merges.

## Sources
- notes/items/arxiv-org-abs-2603-15911.md: Zhong et al., RQ3, a modified Jaccard over terms; counts only suggestion blocks and misses fixes done another way

## History
- 2026-11-17 b83: created from the Human-AI Synergy in Agentic Code Review study
