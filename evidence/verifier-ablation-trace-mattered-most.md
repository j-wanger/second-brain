---
name: Reading the trace mattered most in an evidence-first verifier
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
  - {to: quote-bound-judgment, as: evidence-}
---
Removing trace access cost an evidence-first verifier 0.15 F1, removing claim verification 0.03, and removing its mechanical checks nothing.

## Sources
- notes/items/arxiv-org-abs-2610-17724.md: section 6.1 ablations; one agent, one domain

## History
- 2026-11-16 b43: created from the Sauron evidence-first verifier paper
- 2026-11-16 f-b43: also attached as evidence- on quote-bound-judgment (verifier b43, log 6197): claim verification cost only 0.03 F1 and mechanical checks nothing, a limit on code-checked citations
