---
name: Giving the judge source code moved only its parameter scores
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Over 199 tools, giving the rubric judge each tool's source code raised its parameter explanation score for the same descriptions from mean 1.401507537688442 to 1.9819095477386934, 146 tools improving; other parts barely moved, and purpose fell slightly.

## Sources
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: wilcoxon_grounding_vs_non_grounding_results.csv; one-sided tests, judge model not stated

## History
- 2026-11-17 b103: created from the tool-description replication package
- 2026-11-17 f-b103: restated as a grader finding and moved from tool-interface-is-context to check-the-scoring-instrument (verifier b103, log 14903): the comparison is grading with vs without source code, not grounded vs ungrounded descriptions
