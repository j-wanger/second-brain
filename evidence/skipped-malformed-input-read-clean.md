---
name: A scan hook skipped malformed input and reported a clean scan
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A secret scanner's hook mode skipped unparseable input lines and unresolvable ids, then logged no commits to scan, marked the scan complete and exited 0, so malformed input read as a clean scan.

## Sources
- notes/items/gh-betterleaks-betterleaks-issues-347.md: PR 345, read from the patch, not run

## History
- 2026-11-16 b44: created from betterleaks issue 347 and PR 345; a guard that could not read its input passed
