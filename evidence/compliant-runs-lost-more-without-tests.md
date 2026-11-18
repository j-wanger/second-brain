---
name: Runs that obeyed a test-run ban lost up to about five points
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Among runs that obeyed a prompt ban on test execution, Claude Code resolved 1.2 (N=82) and 4.8 (N=84) points fewer than unrestricted runs; Codex moved +1.0 and -2.0. Subsets were self-selected by compliance.

## Sources
- sources/repos/mathieu0905__To_Run_Or_Not_To_Run.md: artifact compliant_subset.md, SWE-bench Lite and Verified; post-hoc subsets, one run per cell, no significance test reported
- conflicts with: no-test-runs-barely-moved-resolve

## History
- 2026-11-18 f-b139: created (verifier b139, log 19108): the compliant-subset analysis is a separate measurement whose -4.8 gap cuts against 'barely moved', moved off that finding's Sources line
