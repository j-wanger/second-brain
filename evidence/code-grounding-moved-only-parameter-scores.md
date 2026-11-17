---
name: Source-code grounding moved only the parameter part of rubric scores
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Over 199 paired tools, grounding descriptions in source code raised the model-judged parameter explanation score from mean 1.401507537688442 to 1.9819095477386934, 146 tools improving; other parts barely moved, and purpose fell slightly.

## Sources
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: wilcoxon_grounding_vs_non_grounding_results.csv; one-sided tests, judge model not stated

## History
- 2026-11-17 b103: created from the tool-description replication package
