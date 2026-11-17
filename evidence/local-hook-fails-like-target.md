---
name: A resolve hook makes the local platform fail like the target
kind: technique
attached_to:
  - {to: pass-on-one-platform-not-another, as: technique}
---
A 7-line module resolve hook rejects specifiers starting with a single slash, so macOS fails the way Windows does; it caught raw imports, preloads and a child process, adding about 33 ms per process (28.6 to 61.7 ms, 10 runs).

## Sources
- notes/items/gh-nodejs-node-issues-31710.md: the note author's replay on one machine; children spawned with a clean environment would bypass it (inferred)

## History
- 2026-11-16 b46: created from Node issue 31710
