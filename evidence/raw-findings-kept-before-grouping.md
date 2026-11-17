---
name: Record every raw finding before deduplicating
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Write every raw reviewer finding to a triage file before any deduplication; rejected findings stay in the file with a reason, and grouping by root cause comes last, so an orchestrator cannot silently drop real findings.

## Sources
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD step-03-triage.md; prompt text only, unmeasured

## History
- 2026-11-16 b45: created from BMAD-METHOD
- 2026-11-16 b57: Sources line from smell-check
- 2026-11-16 f-b57: smell-check Sources line removed (verifier b57, log 8766): keeping a reason on dismissed findings shares the topic, not this write-everything-before-dedup statement; moved to derived-knowledge-checkable-against-origin
