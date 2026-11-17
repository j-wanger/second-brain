---
name: Test refiners copied observed output values into expectations
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
In one test-refinement loop, 12-22% of refinement rounds added an expected literal copied from the observed trace.

## Sources
- notes/items/gh-sohailtsm-requirements-as-the-oracle.md: decision log D-77; Llama 3.1 8B 4-bit, REST scenarios

## History
- 2026-11-16 b57: created from requirements-as-the-oracle
