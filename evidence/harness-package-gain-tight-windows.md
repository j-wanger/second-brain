---
name: Changing only the harness package raised solutions at tight windows
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
With model, tasks, window, tools and evaluator fixed, one harness package raised complete solutions from 43 to 72 of 169 at a 20,480-token window and from 31 to 72 of 316 at 49,152.

## Sources
- notes/items/arxiv-org-abs-2608-26218.md: Tables 2, 6-8; F2PF 28% to 49% on Verified; the frozen package transferred to three other models, Nemotron gaining least (16 to 25); tuned on the same benchmark families, not ablated, one greedy run per task, quantized local models
- sources/repos/sydches__yuj.md: repo study of paper/README.md; one control and one treatment run per task, package not split per rule, not rerun on the current harness
- sources/repos/garrytan__g-harness-evals.md: compendium.md's secondhand summary of the same paired A/B (context trimming plus stall detection), not the repo's own measurement

## History
- 2026-11-16 b54: created from Same Model, Different Harness
- 2026-11-18 b158: Sources line from the Yuj repo study; statement unchanged
- 2026-11-18 f-b158: verifier b158 (log 20998): also attached as evidence+ to judge-context-handling-at-tight-windows, whose Implementations line no longer restates these numbers; statement unchanged
- 2026-11-23 b179: Sources line from g-harness-evals note item 38 (measurement lens); statement unchanged
