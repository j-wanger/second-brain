---
name: "Record each check run with its own exit status, scope and staleness"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
  - {to: bind-check-to-hash, as: technique}
---
Keep a ledger of check runs with kind, scope (targeted or full), the check's own exit status and staleness after later edits; runs hidden behind a pipe or '|| true' are unattributed and do not count.

## Sources
- notes/items/arxiv-org-abs-2609-00006.md: Hermes agent/verification_evidence.py, 805 lines, read by the note
- notes/items/gh-bekirefeoglu-proof-of-green.md: a test command counts only if later segments join by && and pipes run under pipefail, so a run followed by ; echo or piped to tail is no pass
- sources/repos/BekirEfeoglu__proof-of-green.md: README and adapters; ;, || true, pipes without pipefail and background runs mask the result, and the block reason names the masking command

## History
- 2026-11-16 b33: created from the Harness Engineering source study
- 2026-11-16 b44: Sources line added from proof-of-green
- 2026-11-17 b89: Sources line from the proof-of-green repo note
