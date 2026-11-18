---
name: A code-search tool cut cost far more than it raised reward
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
With a code-search tool in place of local source, mean cost per task fell from $0.7333 to $0.5121 (-30.16%) over 392 pairs and wall clock fell 36.22s (-9.87%), beside a mean reward gain of +0.0349.

## Sources
- sources/repos/sourcegraph__CodeScaleBench.md: TECHNICAL_REPORT.md; one model, one pair per task, filtered to runs with output tokens and at least 10 s of agent time

## History
- 2026-11-18 b157: created from the CodeScaleBench repo study
