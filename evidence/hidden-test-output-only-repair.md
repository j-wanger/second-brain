---
name: Repair against a hidden test, showing only its failing output
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Run the repair gate in a separate verifier sandbox that resets to base, applies the patch and hidden test, runs, and resets; the repairing model sees only the failing output, never the test source or verifier files.

## Sources
- sources/repos/MSR-Orchard__execcritic.md: selfrepair_gentest.py, test_source_visibility hidden_verifier_only; unmeasured

## History
- 2026-11-17 b98: created from the ExecCritic repo study
