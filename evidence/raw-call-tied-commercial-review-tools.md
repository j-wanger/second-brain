---
name: One raw model call tied the best commercial review tools
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On a 50-PR review benchmark judged by one panel, a single tool-less model call at low effort (F2 64.4, $0.142 per PR) ranked above all 21 commercial review tools (best F2 62.2), in the same tie group.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: README and reports/full-r123; tools judged once from published findings, models over three passes; the authors build a competing product

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study
