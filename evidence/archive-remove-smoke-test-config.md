---
name: Audit agent config by archiving, removing and smoke-testing
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Archive the agent's config with a one-command restore, run a diagnostic and review its memory, remove what is flagged, run a real task without it, then keep the cut or restore. The run is a smoke test, not a proof.

## Sources
- notes/items/addyosmani-com-blog-audit-your-agent-files.md: the post's five-step audit with Claude Code's /doctor; not run by the note author

## History
- 2026-11-16 b40: created from Osmani's agent-file audit post
