---
name: Record every raw finding before deduplicating
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Write every raw reviewer finding to a triage file before any deduplication; rejected findings stay in the file with a reason, and grouping by root cause comes last, so an orchestrator cannot silently drop real findings.

## Sources
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD step-03-triage.md; prompt text only, unmeasured
- notes/items/gh-zhen-bo-smell-check.md: dismissed audit findings keep a removal reason in the finding schema, so the auditor can be audited
- notes/items/gh-anthropics-claude-code-security-review.md: excluded security findings stay in the results JSON with their filter stage, reason and justification

## History
- 2026-11-16 b45: created from BMAD-METHOD
- 2026-11-16 b57: Sources line from smell-check
- 2026-11-16 f-b57: smell-check Sources line removed (verifier b57, log 8766): keeping a reason on dismissed findings shares the topic, not this write-everything-before-dedup statement; moved to derived-knowledge-checkable-against-origin
