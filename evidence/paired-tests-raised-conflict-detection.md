---
name: "Showing the test agent both test versions raised conflict detection"
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
When the test-translation agent saw the original and mutated tests together, conflict detection rose by 0.17 to 0.25 and certification by 0.11 to 0.19 across models, pointing to aligning tests with the spec as the weak stage.

## Sources
- sources/repos/prmbiy__specguard.md: RESULTS.md paired rows; an easier information setting than deployment, not directly comparable; four models, one run each

## History
- 2026-11-18 b149: created from the SpecGuard repo study
- 2026-11-18 f-b149: verifier b149 (log 19984): attached to checker-sees-intent-not-code, the idea of split-spec-and-test-transcription whose information setting the paired run varies (owner ruling 2026-11-17); check-the-scoring-instrument kept as the second attachment; statement unchanged
- 2026-11-19 b169: moved from check-the-scoring-instrument to checker-sees-intent-not-code (consolidation): varies the checker's information, not an invariant check of grading code
