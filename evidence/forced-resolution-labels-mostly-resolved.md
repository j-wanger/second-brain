---
name: Under forced resolution labels most bot review comments read as resolved
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence-}
---
Where authors had to label every LLM review-bot comment, 73.8% were Resolved and 21.3% Won't Fix, but the Resolved share ranged from 55% in one project to 90% in another, so the rate varied by team.

## Sources
- notes/items/arxiv-org-abs-2412-18531.md: Beko case study, Section IV; 3 of 10 projects analysed; the note infers that forced labels get resolved to clear the queue (unmeasured, all projects had the same regime); the paper has internal inconsistencies

## History
- 2026-11-17 b83: created from the Beko review-bot case study
- 2026-11-17 f-b83: statement no longer says the rate tracks the labelling regime (verifier b83, log 12728): every project had the same forced-label regime, so the spread shows variation by team only; the regime cause moved to Sources as the note's inference
