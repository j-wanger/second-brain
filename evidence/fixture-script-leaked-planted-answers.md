---
name: A fake-data script and a PR description leaked planted answers to a reviewer
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
In a planted-defect review experiment, the prompt-only reviewer read the planted problems from the fake-data script left in the repo, and one PR description stated the problem; both runs were discarded and re-run.

## Sources
- sources/repos/terzioglub__invoices-api.md: README; run 1 (PRs #2 to #37) discarded after the script leak; the unique email run re-run with a neutral description (#74 to #82)

## History
- 2026-11-18 b159: created from the invoices-api experiment repo
