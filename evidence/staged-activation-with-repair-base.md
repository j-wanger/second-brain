---
name: Activate a self-edited harness only after a gate, from a frozen snapshot
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
  - {to: stage-harness-change-live, as: technique}
---
A self-editing harness runs from its last accepted snapshot, read-only; edits go to a separate candidate, gated by a model-free viability check before evaluators. On failure the harness rolls back, keeping the candidate as the repair base.

## Sources
- notes/items/gh-proteus-evolve-proteus.md: docs/EPISODE.md sections 2-4 and native_activation.py; a source-tree hash proves which tree booted; unmeasured
- notes/items/gh-letta-ai-letta-code.md: Letta Code reflects in its own git worktree and branch; only a clean merge or no change consumes the transcript, dirty work is discarded and retryable, and a pre-commit validator gates the merge
- sources/repos/proteus-evolve__Proteus.md: docs/EPISODE.md and episode.py; all four phases run the same read-only active snapshot, and a failed candidate is committed as rejected and handed back for repair; unmeasured

## History
- 2026-11-16 b23: created from Proteus
- 2026-11-16 b31: Sources line from Letta Code; statement unchanged
- 2026-11-18 b150: Sources line from the Proteus repo study; statement unchanged
- 2026-11-19 b168: attached to stage-harness-change-live as technique (promotion pass): a self-edited harness activates only after a gate and rolls back on failure
