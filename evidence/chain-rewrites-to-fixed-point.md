---
name: Chain structural rewrites from one seed fact to a fixed point
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Turn one seed fact, such as a flag call always being true, into a deep cleanup by chaining scoped structural rewrite rules; rescan whenever a new global rule appears, and stop when none does.

## Sources
- notes/items/gh-uber-piranha.md: Piranha's rule graph and perform_cleanup loop; the post claims wide use but gives no acceptance rate, cost or time per cleanup

## History
- 2026-11-16 b39: created from the Piranha study
