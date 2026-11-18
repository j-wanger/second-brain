---
name: Appending omitted literals cut facts lost in summarizing
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
Appending a bounded residue of regex-mined literal tokens the summarizer omitted cut lost facts from 8/15 to 3/15 on one generated session and raised at-risk recall from 0.000 to 0.200. Three runs per side, two cases, one model.

## Sources
- sources/repos/akitaonrails__ai-memory.md: consolidation literal-fidelity benchmark; kept-fact recall unchanged at 0.857; the mechanism was uncommitted when measured

## History
- 2026-11-17 b111: created from the ai-memory repo study
