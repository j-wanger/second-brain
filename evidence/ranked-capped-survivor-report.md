---
name: Report surviving mutants as ranked plain sentences under a hard cap
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Render each surviving mutant as a plain sentence from its source line, rank changed-in-diff first, then public API, then mutator severity; dedupe, cap at 10 survivors and 1,800 characters, and end with one footer: do not weaken code.

## Sources
- notes/items/gh-keyboardsamurai-mutagate.md: plainMutation() in scripts/mutagate.mjs
- sources/repos/keyboardsamurai__mutagate.md: scripts/mutagate.mjs, at most 10 deduplicated survivor lines within 1800 characters and one shared footer to kill survivors with tests, not by weakening code

## History
- 2026-11-16 b53: created from mutagate
- 2026-11-18 b135: Sources line from the mutagate repo study; statement unchanged
