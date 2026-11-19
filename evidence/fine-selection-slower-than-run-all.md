---
name: Finer test selection lost to coarse selection on total time
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
  - {to: validate-test-selection-against-full-suite, as: evidence+}
---
Class-level test selection beat method-level on end-to-end time. A coarse selector ran more tests than a fine-grained one yet finished faster, and the fine-grained one was slower than running everything, since analysis and collection cost exceeded the execution saved.

## Sources
- notes/items/doi-org-10-1145-2771783-2771784.md: Ekstazi against FaultTracer, sections 4.5 and 4.6

## History
- 2026-11-16 b35: created from the Ekstazi paper
- 2026-11-19 b170: also attached to validate-test-selection-against-full-suite as evidence+ (consolidation): member of the new idea validate-test-selection-against-full-suite: selection overhead exceeded the execution saved; it stays on judge-part-changes-by-whole-run
