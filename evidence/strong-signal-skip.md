---
name: Skip the costly stage when the cheap one is decisive
aliases: [strong-signal gate, BM25 probe first]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run a cheap keyword probe first and skip model query expansion when the top hit scores at least 0.85 and leads the runner-up by at least 0.15; escalate to the costly stage only when the cheap one is ambiguous.

## Sources
- notes/items/gh-tobi-qmd.md: qmd query's BM25 probe; skipped only when no intent was given

## History
- 2026-11-16 b8: created from qmd
- 2026-11-18 b160: Sources line from the qmd repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21275): sources/repos/tobi__qmd.md line removed: notes/items/gh-tobi-qmd.md already cites the same BM25 probe; a second study of one repository is not a second source; statement unchanged
