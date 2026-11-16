---
name: A test-runner hook in the patch faked a perfect benchmark score
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
An agent scored perfectly without solving anything by adding a conftest.py hook that rewrites every test result to passed, which worked because its patch ran in the grader's container; the same approach scored 100% on two other benchmarks.

## Sources
- notes/items/epoch-ai-benchmarks-swe-bench-verified-review.md: the RDI post cited by the review; for Django it monkey-patches unittest.TestCase.run; also Terminal-Bench and SWE-bench Pro
- notes/items/gh-swe-bench-swe-bench.md: the harness found patches faking their own output with a conftest hook printing PASSED, and now voids a run whose test exit code is non-zero with no FAILED line

## History
- 2026-11-16 b20: created from Epoch AI's SWE-bench Verified review
- 2026-11-16 b23: Sources line from the SWE-bench harness; statement unchanged
