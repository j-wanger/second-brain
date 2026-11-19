---
name: Tag each task solvable or by named defect, and report per tag
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
  - {to: task-instruction-matches-hidden-tests, as: technique}
---
Tag each task as solvable or with one named defect class (such as implicit naming or unstated required knowledge) and report scores for each tag.

## Sources
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 labels A and B1-B7, sec 3.5 and 4.3
- sources/repos/SWE-rebench__SWE-rebench-V2.md: prompts/annotations/meta_info.j2 has a model judge assign A or B1-B11 before a task is used for RL

## History
- 2026-11-16 b17: created from SWE-rebench V2
- 2026-11-17 b104: Sources line from the SWE-rebench V2 repo study
- 2026-11-19 f-b170: verifier b170 (log 22924): also attached to task-instruction-matches-hidden-tests (technique): tagging tasks with spec defects such as implicit naming is a way to find instruction-test mismatches, held here in place of the removed SWE-rebench V2 Implementations line; kept on no-weighted-composite-score
