---
name: Serve sandbox mounts through a host provider that can hide paths
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Serve each sandbox mount through a host-side provider; a shadow provider hides paths by predicate, denies or redirects writes, and checks realpath to block symlink bypasses, so a test writer can see a module's interface but never its implementation.

## Sources
- notes/items/gh-earendil-works-gondolin.md: ShadowProvider in host/src/vfs/shadow.ts; the test-writer use is the note's proposal

## History
- 2026-11-16 b63: created from Gondolin
- 2026-11-17 b122: Sources line from the Gondolin repo note
- 2026-11-17 f-b122: verifier b122 (log 16982): Gondolin repo Sources line removed; the earlier Gondolin line already cites ShadowProvider in host/src/vfs/shadow.ts
