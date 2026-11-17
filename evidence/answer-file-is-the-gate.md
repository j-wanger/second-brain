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

## History
- 2026-11-16 b36: created from Codeman
- 2026-11-16 b45: Sources line from the pi-cowboy study
