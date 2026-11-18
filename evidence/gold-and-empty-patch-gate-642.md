---
name: "A verifier gate passed every gold patch and no empty patch"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
On one benchmark release, the reference patch resolved 642 of 642 tasks and the empty patch resolved none (0 spurious passes); 3 oracle and 3 empty-patch trials hit sandbox errors and passed on re-run.

## Sources
- sources/repos/scaleapi__SWE-bench_Pro-os.md: SWE-bench Pro v2/GATE.md; one gate run on Harbor 0.22, 50 concurrent; checks the verifier only with oracle and empty patches, not adversarial agent patches

## History
- 2026-11-18 b154: created from the SWE-bench Pro repo study; a measured result of the polarity gate, kept apart from the technique per the 2026-11-17 ruling
