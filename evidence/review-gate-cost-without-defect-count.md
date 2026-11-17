---
name: Per-task review gates cost 30 to 120 minutes per PR with no defect count
status: dropped
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Model review gates run per task cost 30 to 120 minutes per pull request over 50+ PRs; no defect count or token cost was reported, so nothing shows fewer defects reached main.

## Sources
- notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md: the author's report; no defect counts and no token cost

## History
- 2026-11-16 b41: created from the Orca reviewer-gates post
- 2026-11-16 f-b41: dropped (verifier b41, log 5564): an author time estimate with no measured result is not a finding; now an Implementations line on cost-beside-accuracy marked avoid
