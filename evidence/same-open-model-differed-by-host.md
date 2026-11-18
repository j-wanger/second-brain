---
name: The same open model behaved differently on different serving hosts
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Serving one open model through different hosts changed its behaviour: one host cut long generations and mapped low effort to high, another ran it with thinking off, and others emitted 30,000 to 42,000 output tokens on the same PR.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: docs/LESSONS.md; observed in runs, not a controlled comparison; the harness pins the provider with fallbacks off for eval calls

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study
