---
type: run
id: exp-index-size
preregistered: true
tests: [keep-loaded-context-small, memory-index-retrieve-read, precompute-before-the-question]
feature: index-and-find
artifacts: [scripts/small_index.py, scripts/score_planted.py, review/runs/exp-index-size/]
status: planned
---
## Question
The resolver loads INDEX.md, which lists every idea with its statement (7,124 words at round b51, 12,903 now). Does loading a small index (idea slugs by hub, no statements), and finding statements with `./sb find` and reading files, change how often the resolver reaches the outcomes an independent labeller expected?

## Design
- Store copies at the start commit of round b51 (88012a00), one per run. One batch "x1" of the 12 planted sources of round b51 to b54 (planted-b51-expectations.json, 21 expected outcomes written before that round), with their saved extraction files.
- Arm full: the INDEX.md of that commit. Arm small: INDEX.md replaced by scripts/small_index.py output (hubs, idea slugs with parent nesting, no statements, with a line saying to use ./sb find and read files). Everything else identical: the production resolver prompt, PROCESS.md of that commit, the same model.
- Two runs per arm. Measure: expectations reached (scripts/score_planted.py), mean per arm; subagent tokens per run.

## Prediction
The small arm reaches no fewer expectations than the full arm minus 2 (of 21), averaged per arm, and uses fewer tokens per run. Wrong if the small arm's mean is lower by more than 2, or if it uses more tokens.
