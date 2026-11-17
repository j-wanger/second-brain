---
name: Prompt for differential tests with execution traces to the change
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
To tell a passing patch from the reference, prompt with up to 10 public APIs reaching the changed code by shortest trace, both patches' call traces, and the patch cut to triggered files; repair reference failures up to twice.

## Sources
- sources/repos/ZJU-CTAG__PatchDiff.md: framework.py, extractor.py, llm.py; 10 samples per request, 3 example tests, repair told to adjust failing assertions; unmeasured in the repo

## History
- 2026-11-17 b109: created from the PatchDiff repo study
