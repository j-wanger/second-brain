---
name: Inject standing context outside history, or re-render it at each loss point
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Inject standing context at the model-call boundary, outside stored history, rendered once per session and cached, so it reapplies byte-stable after retries and compaction. If stored in history, re-render it at session start, after compaction and at sub-agent start.

## Sources
- sources/repos/aerovato__operator-memory.md: .operator-shared/specs/reference/implementation.md; transform pathway for OpenCode and Pi, persisted pathway for Codex (unmeasured)
- sources/repos/aerovato__operator-memory.md: packages/codex/src/hook.ts re-injects on startup, clear and compact, not resume or fork whose history holds it, and blocks the session when rendering fails or is empty

## History
- 2026-11-17 b110: created from the operator-memory repo study
