---
name: Letting a test-writing agent run the application raised its scores
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
With runtime packs that let the agent run the application, one agent and model scored 93.2 Pass@1 and 36.4 KillComplete@1, against 82.8 and 33.8 without them.

## Sources
- sources/repos/code-philia__Req2Test-Bench.md: leaderboard rows; the two rows also differ in prompt and partly in model update, single generation per instance

## History
- 2026-11-17 b119: created from the Req2Test-Bench repo
