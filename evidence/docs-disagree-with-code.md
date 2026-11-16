---
name: Tools' docs disagree with their code
aliases: [wiki versus code, summary repeats the docs]
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
Read against code, tools' docs were wrong: one wiki on its window (60 vs 45 days), broken-commit rule and routing, repeated by a summary; a scanner's docs say pushes over 50 commits go unscanned; it scans the newest 50.

## Sources
- notes/items/go-dev-wiki-watchflakes.md: Go's watchflakes wiki against cmd/watchflakes
- notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md: ggshield's integration docs say pushes over 50 commits are not scanned; the code keeps and scans the newest 50

## History
- 2026-11-16 b8: created from Go's watchflakes
- 2026-11-16 b8: Sources line from the ggshield pre-push reference; statement widened to cover both tools (same batch)
