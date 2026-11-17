---
name: "Extreme mutation was much cheaper than classic mutation but coarse"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Whole-body method mutation made far fewer mutants and ran much faster than a classic mutation engine, but its authors call the results coarse and not a replacement for classic mutation testing.

## Sources
- notes/items/gh-stamp-project-pitest-descartes.md: Descartes comparison page; no numbers in the note
- sources/repos/STAMP-project__pitest-descartes.md: comparison.md table, e.g. commons-cli 271 mutants in 0:00:13 against 2560 in 0:01:26; one run per project, no hardware stated

## History
- 2026-11-16 b28: created, from Descartes
- 2026-11-17 b104: Sources line from the Descartes repo study, with the table's numbers; statement unchanged
