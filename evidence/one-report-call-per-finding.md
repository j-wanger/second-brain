---
name: A reviewer reports each finding through one allowed tool
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Allow the headless reviewer a single report tool (file, line, summary, failure scenario), called once per finding, which appends atomically to a per-run file. Parse stdout only as a fallback and record which channel answered.

## Sources
- notes/items/gh-alibaba-aacr-bench.md: Claude Code and Codex reviewer launchers; read, not run
- sources/repos/alibaba__aacr-bench.md: report tool appends each finding to a per-instance file; stdout parsed as a second channel and the chosen source recorded

## History
- 2026-11-16 b36: created from AACR-Bench
- 2026-11-17 b112: Sources line from the aacr-bench repo study
