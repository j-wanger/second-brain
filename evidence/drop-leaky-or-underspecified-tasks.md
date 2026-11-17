---
name: Drop benchmark tasks that leak the fix or lack information
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
Hand-classify benchmark tasks and drop those whose description contains the exact patch, suggests a misleading fix, or gives too little information to solve.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: Lite-S, section 6.2
- notes/items/gh-openautocoder-agentless.md: repo study: the hand classification of SWE-bench Lite problems and the filtered subset are published in classification/

## History
- 2026-11-16 b49: created from Agentless
- 2026-11-16 b57: Sources line from the Agentless repo study
