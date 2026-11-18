---
name: Daily agent tokens rose; flat run counts were not observed
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
One repository's agent workflows went from ~80.1M daily tokens in April 2026 to ~101.8M in late May, peaking at 138 million. An agent-written analysis credited turns per run and workflow-catalog growth, but the collector capped runs near 100 a day.

## Sources
- sources/repos/github__gh-aw.md: an agent-written analysis; run counts capped near 100/day by the collector; data gaps May 6–19; one repository

## History
- 2026-11-17 b128: created from the gh-aw repo study
- 2026-11-17 f-b128: statement and name no longer assert flat runs as observed (verifier b128, log 17753): run counts capped by the collector cannot show runs stayed flat; evidence+ on cost-beside-accuracy kept, as no held idea fits better
- 2026-11-18 f-fix-b131: statement credits both causes the analysis gives, turns per run and workflow-catalog growth; the evidence+ on cost-beside-accuracy stays as the f-b128 line above says, kept because no held idea fits better, and the f-b128 log line's 'left for the owner' is superseded by this (verifier fix-b131, log 18515)
