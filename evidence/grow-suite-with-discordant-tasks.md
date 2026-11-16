---
name: Grow an evaluation suite with tasks that separate candidates
aliases: [budget inversion, re-mine saturated suites]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Size an internal suite for the gap it must detect and track effective size per candidate set. Add a task only when it is discordant between current candidates and leans one way; re-mine tasks as the suite saturates.

## Sources
- notes/items/arxiv-org-abs-2609-17394.md: Sec. 6.1 (p11_what_would_it_take.py) and Sec. 6.2
- notes/items/arxiv-org-abs-2609-11987.md: the note warns that selecting the evaluation pool toward discordant tasks inflates apparent effects, so the audit split stays random and untouched; this conflicts with the selection rule above when the grown suite is also the scoring pool (unmeasured; the case to avoid)

## History
- 2026-11-16 b7: created from the SWE-bench convergence audit
- 2026-11-16 f-b18: Harness or Model? warning added as an unmeasured bound, the case to avoid (verifier b18 missed item: it had been folded into a finding's Sources line)
