---
name: Refining skills without a verifier helped only good starting skills
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: mixed}
---
An agent attempting the task without the verifier, reflecting and rewriting retrieved skills raised one model 40.1 to 48.2, did nothing from retrieved-only skills (38.4 to 37.9), and hurt another (33.5 to 26.7).

## Sources
- notes/items/arxiv-org-abs-2604-04323.md: section 4; one pass, no selection step; it helped only when LLM-judged starting coverage was about 3.8 or higher of 5

## History
- 2026-11-16 b30: created from the skills-in-the-wild benchmark
- 2026-11-18 x: attached both for and against self-correction-needs-external-signal; now one mixed attachment (owner ruling: mixed type)
