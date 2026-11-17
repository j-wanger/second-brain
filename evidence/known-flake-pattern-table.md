---
name: Match failures against a table of normalized known-flake patterns
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Turn each log's final failure message into a regex by wildcarding variable tokens (paths, versions, timestamps, PIDs), and keep a table of known flaky patterns: a match means one rerun, no match means investigate.

## Sources
- notes/items/arxiv-org-abs-2602-02307.md: the paper's normalization step; the rerun-or-investigate rule is the note's proposal

## History
- 2026-11-16 b32: created from Flaky Builds in GitHub Actions
- 2026-11-16 b41: Sources line from the SAP HANA flaky-symptom paper
- 2026-11-16 f-b41: SAP HANA Sources line removed (verifier b41, log 5607): exact-hash lookup with no re-run on a match contradicts this rule; now its own technique flake-symptom-hash-skips-rerun
