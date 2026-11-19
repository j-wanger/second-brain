---
name: Poisoned, clashing, distracting and padded context barely hurt on one easy task
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
  - {to: consolidate-tools-by-task, as: evidence-}
  - {to: measure-effective-context-length, as: evidence-}
---
On one easy coding task, poisoned notes, clashing corrections, 60K or 145K tokens of distracting logs and tool lists padded to 30 or 95 tools left three models passing 5/5 on nearly every cell.

## Sources
- notes/items/gh-promtengineer-context-rot-lab.md: near ceiling, 5 runs per cell; the log cells cannot be rerun from the repo
- sources/repos/PromtEngineer__context-rot-lab.md: README and results_final.txt; the one 4/5 cell, 27B at about 60K tokens, failed the no-legacydb check, not the retry checks

## History
- 2026-11-16 b60: created from the context-rot-lab repo study
- 2026-11-17 b102: Sources line from the context-rot-lab repo note (sources/repos path)
- 2026-11-18 f-assess: attached to measure-effective-context-length as evidence- (assessment item 2); 60K and 145K tokens of padding left passes near 5/5 on one easy task, so length alone did not cut usable length there; existing attachments kept, as the finding still bears on them
