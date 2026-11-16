---
name: The worker's answer file, not its printed marker, ends the wait
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
The worker writes its full answer to a token-named file, then prints a done marker typed in halves so the prompt's own echo never matches. A file that holds still across two polls counts even when the marker never matches.

## Sources
- notes/items/gh-ark0n-codeman.md: the skill's sendmark; read, not run

## History
- 2026-11-16 b36: created from Codeman
