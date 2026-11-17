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
- sources/repos/OpenAutoCoder__Agentless.md: classification/README.md, the filtered Lite-S subset

## History
- 2026-11-16 b49: created from Agentless
- 2026-11-16 b57: Sources line from the Agentless repo study
- 2026-11-17 b92: Sources line from the ContextBench repo study
- 2026-11-17 f-b92: ContextBench line removed (verifier b92, log 13692): a vendored copy of the Agentless classification README already cited by the b57 line
- 2026-11-17 b100: Sources line from the Agentless repo study (sources/repos)
