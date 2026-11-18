---
name: Daily agent tokens grew within runs while run counts stayed flat
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Across one repository's agent workflows, daily tokens rose from ~80.1M in April 2026 to ~101.8M in late May, peaking at 138 million, while run counts stayed nearly flat; the growth came from within each run.

## Sources
- sources/repos/github__gh-aw.md: an agent-written analysis; run counts capped near 100/day by the collector; data gaps May 6–19; one repository

## History
- 2026-11-17 b128: created from the gh-aw repo study
