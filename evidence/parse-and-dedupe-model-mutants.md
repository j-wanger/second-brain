---
name: Drop unparseable, unchanged and duplicate model mutants by code
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Parse each model-proposed mutant; drop syntax errors, candidates identical to the original, duplicates, and a mutant whose span and replacement sit inside another's.

## Sources
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus MutantGenerator.ts isDuplicate, with @babel/parser
- notes/items/gh-neu-se-llmorpheus.md: isDuplicate dedupes only among model mutants; no equivalent filter and no check against operator mutants (grep)
- notes/items/gh-neu-se-llmorpheus.md: its substring denylist (let, default) can reject valid code; filter by syntax tree (inferred)
- notes/items/arxiv-org-abs-2603-24560.md: SMART's mutants come as JSON before/after pairs; the note proposes dropping identity and duplicate edits by code, then a load check
- sources/repos/githubnext__llmorpheus.md: the repo study: fenced-block answers extracted by regex; candidates identical to the original, failing a Babel parse or duplicated are dropped and each drop counted
- sources/repos/neu-se__llmorpheus.md: MutantGenerator.ts, regex extraction and Babel parse

## History
- 2026-11-16 b25: created from LLMorpheus
- 2026-11-16 b28: Sources line added, from the LLMorpheus repo
- 2026-11-16 b28: Sources line added, second line from the LLMorpheus repo (substring denylist)
- 2026-11-16 b67: Sources line from SMART
- 2026-11-17 b128: Sources line from the LLMorpheus repo study
- 2026-11-18 b143: Sources line from the neu-se llmorpheus repo study
