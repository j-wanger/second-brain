---
name: Some agents' patches were five or six times the gold patch size
kind: finding
attached_to:
  - {to: flag-unrequested-changes, as: evidence+}
---
On SWE-bench Verified, two agents over-modified: HoneyComb averaged 47.5 total edited lines against 7.7 for gold, and SWE-agent with Claude 3.5 averaged 43.4 against 7.9.

## Sources
- notes/items/arxiv-org-abs-2410-12468.md: Wilcoxon signed-rank against the gold patch

## History
- 2026-11-17 b74: created from the SWE-bench Verified patch audit
