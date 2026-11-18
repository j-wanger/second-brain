---
name: Appending literals the input budget cut kept facts in the summarizer's input
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
Appending to the summarizer's input a bounded residue of regex-mined literal tokens from observations its input budget cut reduced facts missing from the input from 8/15 to 3/15 and raised at-risk page recall 0.000 to 0.200. One model.

## Sources
- sources/repos/akitaonrails__ai-memory.md: consolidation literal-fidelity benchmark; kept-fact recall unchanged at 0.857; the mechanism was uncommitted when measured; the 8/15 to 3/15 and 0.000 to 0.200 figures are from one generated session (seed 1215); 3 runs per side; two cases only (fixture 06 and that seed)

## History
- 2026-11-17 b111: created from the ai-memory repo study
- 2026-11-17 f-b111: restated and reattached from raw-value-summary-key to derived-knowledge-checkable-against-origin, beside rank-observations-into-summary-budget (verifier b111, log 15791): the residue is added to the summarizer's input for what the projection budget cut, not to the summary for what the summarizer omitted
- 2026-11-17 f-fix-b115: Sources line takes back the hedges the f-b111 restatement dropped: one generated session (seed 1215), 3 runs per side, two cases (verifier fix-b115, log 16590); statement unchanged
