---
name: Refuse a shrinking suite and a weakened check config
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Ratchet the check itself: refuse a change that shrinks the test suite, and anchor the check's config by hash so a weakened config is refused.

## Sources
- notes/items/gh-veriker-admit-only-what-rederives.md: the relyable gate's no_shrink ratchet and hash anchor; read, not run; the note rejects no_shrink where deleting tests is wanted
- notes/items/arxiv-org-abs-2610-07289.md: planned check that a repair removes no tests and reverts nothing (unmeasured)

## History
- 2026-11-16 b15: created from veriker admit-only-what-rederives
- 2026-11-16 b42: source added from the low-latency test-repair agent paper
- 2026-11-18 b162: Sources line from the relyable repo study; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21500): sources/repos/veriker__relyable.md line removed: the same no_shrink ratchet and hash anchor are already sourced through notes/items/gh-veriker-admit-only-what-rederives.md; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
