---
name: Search past sessions through skeletons written to scratch files
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Never read whole 1-7MB session files: reduce each to a skeleton (no thinking, tool results dropped, repeated same-tool calls collapsed) written to a scratch file, print one status line, and send at most 5 sessions to a subagent.

## Sources
- sources/repos/slopus__happy.md: .agents/skills/sessions/SKILL.md and scripts/extract-skeleton.py; the orchestrator keeps only paths and small metadata; vendored from another plugin; unmeasured

## History
- 2026-11-18 b156: created from the Happy repo study
- 2026-11-19 f-b169: verifier b169 (missed): moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (technique): reducing each 1-7MB session file to a skeleton before any model reads it is a per-call reduction of bulky raw input
