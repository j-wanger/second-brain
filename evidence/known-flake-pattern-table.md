---
name: Match failures against a table of normalized known-flake patterns
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Turn each log's final failure message into a regex by wildcarding variable tokens (paths, versions, timestamps, PIDs), and keep a table of known flaky patterns: a match means one rerun, no match means investigate.

## Sources
- notes/items/arxiv-org-abs-2602-02307.md: the paper's normalization step; the rerun-or-investigate rule is the note's proposal
- notes/items/arxiv-org-abs-2310-06298.md: stack trace and message abstracted (file and function names kept, digits and hex masked) and looked up by exact hash; SAP calls a match flaky with no re-run, which the note would not copy

## History
- 2026-11-16 b32: created from Flaky Builds in GitHub Actions
- 2026-11-16 b41: Sources line from the SAP HANA flaky-symptom paper
