---
name: Flag an arm whose tools can reach the backend that built the ground truth
kind: technique
attached_to:
  - {to: close-easier-paths-to-the-goal, as: technique}
---
Flag a configuration as possibly tautological when its tools can reach the backend that produced the ground truth, such as the search server or grep, since it may recover the answer key; leave scores unchanged.

## Sources
- sources/repos/sjarmak__codeprobe.md: src/codeprobe/core/bias_detection.py (unmeasured)

## History
- 2026-11-18 b155: created from the codeprobe repo study
