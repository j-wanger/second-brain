---
name: The method that built the oracle beat every agent on the oracle metric
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence+}
---
On a file-list pilot whose oracle was built by one git grep, that grep scored mean F1 0.992 against 0.572 and 0.399 for two agent arms; the metric measured regex reconstruction, and the ranking was retracted.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/investigations/kubernetes-mcp-pilot-timeout-bug/findings.md; 4 valid tasks of 5; the arms also differed on three axes at once

## History
- 2026-11-18 b155: created from the codeprobe repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to label-independent-of-compared-systems (consolidation): an oracle built by one grep favoured that grep over the compared agents, labels drawn from one method
