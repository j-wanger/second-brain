---
name: Only about a third of rejected agent PRs were the agent's fault
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Hand-labelling 353 rejected agent PRs found 35.7% agentic failure, 31.2% non-agentic causes and 33.1% unknown, so a rejection label alone would blame the agent wrongly for about a third and could not be attributed for another third.

## Sources
- notes/items/arxiv-org-abs-2605-22534.md: MSR '26, two annotators, kappa about 0.90 on a calibration subset only; some labels visibly noisy; of 110 non-agentic closures, 54 were for inactivity and about 22 pointed to a duplicate or superseding PR (the note's tally)
- sources/repos/cn-eveer__Agentic-PRs-Analysis.md: the replication package's poster and tables: stratified sample of 717 from 9,799 closed PRs; small per-agent cells

## History
- 2026-11-16 b66: created from the agent-PR merge and rejection study
- 2026-11-17 f-b66: statement no longer counts the unknown third as misattributed (verifier b66, log 10270)
- 2026-11-17 b119: Sources line from the Agentic-PRs-Analysis replication package; statement unchanged
