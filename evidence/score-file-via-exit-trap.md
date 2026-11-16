---
name: Write the score from an exit trap so a crash leaves a result
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
The verifier writes its reward file from an exit trap, so a crash scores 0 rather than leaving no result that could drop out of the count.

## Sources
- notes/items/gh-scaleapi-swe-bench-pro-os.md: SWE-bench Pro V2 tests/test.sh; contrast unparseable-output-is-error-not-zero, which records an error, not a zero; unmeasured

## History
- 2026-11-16 b23: created from SWE-bench Pro
