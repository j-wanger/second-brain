---
name: Show the proposer a ledger of past edits with failures capped
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Log each edit with round, component, hypothesis, diff, score change, cost change and accepted flag; show the proposer the last 40 records, with gate failures capped at 4 so aborts do not drown measured evidence.

## Sources
- notes/items/gh-google-research-rrsi.md: rrsi/history.py; meant to stop the proposer redrawing falsified ideas
- notes/items/gh-twaldin-hone.md: hone's mutator sees a lineage list (episode, approach label, score delta), the parent's 8 lowest and 8 highest of 16 per-example scores, remaining budget and a pointer to the full record
- notes/items/arxiv-org-abs-2410-10762.md: AFlow keeps a per-parent edit record with score before and after and rejects an exact repeat; string equality lets paraphrases through, and every tried edit is rendered as prohibited, winners included
- sources/repos/FoundationAgents__AFlow.md: experience_utils.py records parent, modification, score before and after, succeeded; exact repeats are regenerated, and successes are also labelled prohibited

## History
- 2026-11-16 b21: created from RRSI
- 2026-11-16 b24: gained a Sources line from hone
- 2026-11-16 b29: Sources line from AFlow; statement unchanged
- 2026-11-17 b94: Sources line from the AFlow repo note
