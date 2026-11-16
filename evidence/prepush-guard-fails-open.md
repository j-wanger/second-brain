---
name: A pre-push secret scan failed open in three ways
aliases: [first ref only, newest 50 commits, skip on unreadable range]
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
  - {to: guard-the-boundary-out-of-reach, as: evidence-}
---
Read in code, a pre-push secret scan checked only the first pushed ref, scanned only the newest 50 commits of a larger push, and returned 0 when it could not get the range. No test covered multi-ref pushes.

## Sources
- notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md: code reading of ggshield's pre-push path, not a run

## History
- 2026-11-16 b8: created from the ggshield pre-push reference
