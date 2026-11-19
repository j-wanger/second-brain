---
name: Spec-first property tests found more bugs per test
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
On 25 applications, spec-driven property testing wrote 2.4x fewer property tests than code-driven and found 2.7x as many bugs per test.

## Sources
- notes/items/neurips-cc-virtual-2026-171477.md: abstract only; a per-test measure, the arms differ in test count; models and bug confirmation unknown

## History
- 2026-11-16 b57: created from Spec-Driven PBT
- 2026-11-19 b168: attached to checker-kind-follows-the-spec-form as evidence+ (promotion pass): property tests from the spec found more bugs per test
- 2026-11-19 f-b168: verifier b168 (log 22464): detached from checker-kind-follows-the-spec-form: both arms are property tests; it separates spec-driven from code-driven writing, checker-sees-intent-not-code's claim
