---
name: Most instruction-file sabotages went uncaught
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A mutation run over one agent's instruction files caught 7 of 19 sabotages for $4.59; 7 of the 12 misses were flagged as model defaults by a word-overlap heuristic on one no-plugin run each.

## Sources
- notes/items/gh-jameskomo-config-drift-checker.md: docs/mutation/result.json; the guide calls a single miss "a lead, not a verdict"
- sources/repos/jameskomo__config-drift-checker.md: repo study, docs/user-guide.md: a first run caught 6 of 15; after rules the model followed unprompted were cut, the re-run caught 7 of 19, one run per mutant

## History
- 2026-11-16 b37: created from config-drift-checker
- 2026-11-16 f-b37: detached from scaffolding-expires-with-the-model and the 7 of 12 restated as heuristic flags on single runs (verifier b37, log 5002): the note calls such one-run verdicts noise, so they cannot support that idea; evidence+ on measure-checker-on-a-panel kept
- 2026-11-17 b133: Sources line from the config-drift-checker repo study; statement unchanged
