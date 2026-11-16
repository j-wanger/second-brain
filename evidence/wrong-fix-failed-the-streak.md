---
name: A plausible but wrong flake fix failed the rerun streak
kind: finding
attached_to:
  - {to: zero-count-bounds-the-rate, as: evidence+}
---
A first agent fix for a flaky test addressed a real but irrelevant bug and failed the rerun streak; a second fixer found the actual data race. One case.

## Sources
- notes/items/konghq-com-blog-engineering-how-we-used-agentic-ai-to-fix-kong-gateways-flakiest.md: the cluster_mutex fix, then the session plugin race; the note infers one green rerun would have accepted the first fix

## History
- 2026-11-16 b15: created from Kong's flaky-test post
