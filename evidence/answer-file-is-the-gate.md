---
name: The worker's answer file, not its printed marker, ends the wait
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
The worker writes its full answer to a token-named file, then prints a done marker typed in halves so the prompt's own echo never matches. A file that holds still across two polls counts even when the marker never matches.

## Sources
- notes/items/gh-ark0n-codeman.md: the skill's sendmark; read, not run
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: a sub-agent run settles when its result file, at a path both sides derive from the run id, is non-empty and unchanged across one poll; no marker
- sources/repos/Ark0N__Codeman.md: src/cli-agent.ts wait-tool description: ask for the marker in halves and wait on the joined form, since the prompt's echo is output too

## History
- 2026-11-16 b36: created from Codeman
- 2026-11-16 b45: Sources line from the pi-cowboy study
- 2026-11-17 b88: Sources line from the Codeman repo; statement unchanged
- 2026-11-17 b122: Sources line from the pi-cowboy repo note
- 2026-11-17 f-b122: verifier b122 (log 17011): pi-cowboy repo Sources line removed; the earlier pi-cowboy line already cites the result file settling when unchanged across one poll
