---
name: Count review coverage per file as Read, Partial or Unread
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Put each assigned file in one bucket: Read end to end, Partial with the line ranges read, or Unread; a skimmed file is Partial. Coverage is complete only with zero Partial, Unread and missing; report it apart from the verdict.

## Sources
- sources/repos/uber__submitqueue.md: .agents/skills/autoreview/review.md; a failed assignment puts all its files in Unread; read, not run

## History
- 2026-11-18 b161: created from the SubmitQueue repo note
