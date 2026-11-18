---
name: Strip comments from generated bugs before anyone sees them
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Remove comments from every model-generated mutant before it reaches a judge, grader or agent: generated mutants often carry a comment that states the bug, which leaks the answer.

## Sources
- notes/items/arxiv-org-abs-2501-12862.md: from ACH's judge result; the rule for graders and agent context is the note's inference
- notes/items/arxiv-org-abs-2401-04621.md: DebugBench clean_comments.py diffs buggy against oracle and strips comments only from changed lines, since GPT-4 often annotates its own bug
- sources/repos/thunlp__DebugBench.md: repo study: the generator prompt forbids any comment about the bug, and a cleaner strips comments from lines that differ from the oracle

## History
- 2026-11-16 b25: created from ACH
- 2026-11-16 b70: Sources line added, from DebugBench
- 2026-11-18 b159: Sources line from the DebugBench repo study; statement unchanged
