---
name: A harness rebuilding its whole prompt each turn got almost no cache reads
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
A harness that rebuilds its full prompt (repo map plus file contents) every turn measured about 0.01 cache reads per cache write, against 19-25 for tool-using loops, an effective ~10x cost overhead.

## Sources
- sources/repos/TransformerOptimus__supercoder-eval.md: paper appendix on a 50-instance pilot slice, Aider against the main-study harnesses; the README marks the pilot deprecated and not to be merged with the main study

## History
- 2026-11-17 b106: created from the SuperCoder eval repo
