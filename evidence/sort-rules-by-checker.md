---
name: Sort each rule by what can check it
aliases: [rule buckets, rubric compile]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: enforce-advice-at-action-points, as: technique}
---
Tag each instructing sentence by its checker: a linter, a script (counting, ordering, length), a model judge reading the diff, a check needing the whole repo, or none (process rules). Only judge rules cost a model call.

## Sources
- notes/items/gh-coldteadotai-abide.md: Abide compiles instruction-file rules into five buckets, each quoting the user's words and line
- notes/items/gh-eqtylab-cupcake.md: the note proposes one tag per rule naming the tool that enforces it, or text, so rules held by tools show apart from those that need memory
- notes/items/arxiv-org-abs-2603-00822.md: an LLM router sorts each rule into source, process, deterministic architecture or warn-only semantic checks; a vague rule gets none
- notes/items/gh-resharma-contextcov.md: the same router in src/router.py; one rule may get several engines
- notes/items/arxiv-org-abs-2605-11495.md: Hedwig sorts each plain-language rule into a hard constraint the CLI enforces or guidance retrieved into the prompt, and shows that reading before saving
- sources/repos/coldteadotai__abide.md: the compile guide

## History
- 2026-11-16 b5: created from Abide
- 2026-11-16 b36: Sources line from Cupcake
- 2026-11-16 b39: Sources line added from ctxlint
- 2026-11-16 b41: Sources line from the ContextCov paper
- 2026-11-16 b41: Sources line from the ContextCov repo
- 2026-11-16 m-b39: b41 ContextCov repo line shortened for room (same router as the paper line); statement unchanged
- 2026-11-16 f-b39: ctxlint Sources line removed (verifier b39, log 5414): auditing for a missing enforcing hook is a different statement; now its own technique flag-strong-rules-no-hook-backs
- 2026-11-17 f-b71: verifier b71 (log 11091): Sources line from Hedwig, moved from flag-strong-rules-no-hook-backs; statement unchanged
- 2026-11-17 b119: Sources line from the Abide repo study; statement unchanged
- 2026-11-18 b152: Sources line from the ContextCov repo study
- 2026-11-18 f-b152: verifier b152 (log 20261): the same repository's same claim is already cited on this item: both notes/items/arxiv-org-abs-2603-00822.md and notes/items/gh-resharma-contextcov.md already cite this router; reSHARMA__ContextCov line removed; statement unchanged
