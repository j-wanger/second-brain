---
name: A memory release gate passed after four bundled changes
status: dropped
kind: finding
attached_to:
  - {to: reading-is-a-stage, as: evidence+}
---
A conversation-memory release gate passed 24 of 24 behaviour runs after four bundled changes: excluded session classes included, full-message reads required, citations required, a stronger skill trigger. Reading full messages is itself a pass criterion; no controlled comparison.

## Sources
- sources/repos/kenn-io__agentsview.md: docs/internal agent-memory verification; synthetic local archive with lexical fallback only, and the earlier failures were diagnostics, not a controlled comparison

## History
- 2026-11-17 b134: created from the agentsview repo study
- 2026-11-18 f-b134: restated to name all four bundled changes and the missing controlled comparison; no longer evidence+ on reading-is-a-stage, since calling get_messages is itself a pass criterion; dropped, as no held idea fits a bundled, uncontrolled gate pass (verifier b134, log 18479)
