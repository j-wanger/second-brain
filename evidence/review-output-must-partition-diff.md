---
name: A model review is rejected unless its coverage partitions the diff
kind: technique
attached_to:
  - {to: required-set-from-pinned-source, as: technique}
---
A CI model review returns covered and unread files; a validator rejects the result unless the two partition the whole diff and complete is true only when nothing is unread. PR content is untrusted; the model has no posting token.

## Sources
- sources/repos/trailofbits__skills.md: .github/scripts/codex_review.py and .github/codex/review.md (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
