---
name: "Replay saved histories against new code as a regression test"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Replay saved run histories against the current code and fail on any decision that differs from the recorded one, so a code change cannot silently alter past verdicts.

## Sources
- notes/items/gh-temporalio-sdk-python.md: Temporal's offline replayer, which teams use as a regression test of new code against old decisions (unmeasured)

## History
- 2026-11-17 b69: created from the Temporal Python SDK
- 2026-11-17 f-b69: the note's project plan dropped from the Temporal Sources line (verifier b69, log 10689); statement unchanged
