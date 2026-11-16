---
name: Answers recalled from model memory survived an originality prompt
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
With a prompt block forbidding fetched answers, 4-9% of SWE-bench Multilingual trajectories still succeeded through recalling the upstream fix from model memory.

## Sources
- notes/items/arxiv-org-abs-2609-06780.md: Table 3; judged by an LLM panel whose agreement with humans fell to 70% on network-off success, where recall is hard to judge

## History
- 2026-11-16 b18: created from Shortcutting the Fix
