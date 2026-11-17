---
name: A finding absent from ground truth is not counted as fabricated
kind: technique
attached_to:
  - {to: label-independent-of-compared-systems, as: technique}
---
Label each review comment confirmed (same issue a human raised), plausible (correct but not raised by humans) or fabricated (wrong about the code or citing code not in the diff); absence from ground truth alone never makes it fabricated.

## Sources
- sources/repos/FoundryHQ-AI__swe-prbench.md: judge.py; plausible comments beyond a 0.7 ratio still draw a small penalty

## History
- 2026-11-17 b94: created from the SWE-PRBench repo note
