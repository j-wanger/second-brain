---
name: An agent's own green test run barely predicted correctness
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
  - {to: checker-sees-intent-not-code, as: evidence+}
---
97% of submissions followed a local test run, yet a green local run gave an 8.3% hidden miss rate against 8.6% overall, and 59% of misses followed a clean local run: agents tested what they wrote, not what was asked.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: appendix F.6.4 self-verification census
- sources/repos/amazon-agi__BOBA-bench.md: self-verification census over 55,487 submitted request units; test runs classified by regex

## History
- 2026-11-16 b52: created from BOBA
- 2026-11-17 b113: Sources line from the BOBA-bench repository; statement unchanged
