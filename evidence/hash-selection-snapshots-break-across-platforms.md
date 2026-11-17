---
name: Hash-based selection snapshots broke across platforms
status: dropped
kind: finding
attached_to:
  - {to: bind-check-to-hash, as: evidence-}
---
A build tool's hash-based test-selection snapshots break across operating systems, paths and file permissions, so a snapshot taken on one machine cannot select tests on another.

## Sources
- notes/items/mill-build-org-blog-3-selective-testing-html.md: Mill's snapshots, as the note reports; no counts

## History
- 2026-11-16 b39: created from Mill's selective-testing post
- 2026-11-16 f-b39: dropped (verifier b39, log 5532): a stated property with no measurement or incident; now a bound line on bind-check-to-hash
