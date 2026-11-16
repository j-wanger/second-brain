---
name: A configured model id did not prove which model ran
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Qualifying a review runtime surfaced nine more defects, among them that the configured model id did not prove which model the CLI actually used; record the model the run reports, not the one configured.

## Sources
- notes/items/arxiv-org-abs-2610-10961.md: Appendix A.A

## History
- 2026-11-16 b34: created from the cross-provider review fault-injection study
