---
name: Underspecified tasks scored a fraction of solvable ones
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
  - {to: task-instruction-matches-hidden-tests, as: evidence+}
---
On matched samples, pass@3 was 26-34% on tasks labelled solvable and 4-8% on tasks labelled with a spec defect such as implicit naming or unstated required knowledge, so a pooled score mixes two populations.

## Sources
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 Table 7

## History
- 2026-11-16 b17: created from SWE-rebench V2
- 2026-11-19 f-b170: verifier b170 (log 22924): also attached to task-instruction-matches-hidden-tests (evidence+): tasks whose instruction omits what the tests need scored a fraction of solvable ones, so their failures measure guessing; kept on no-weighted-composite-score
