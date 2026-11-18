---
name: Inject a reminder only when the prompt names the work it concerns
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
A prompt-submit hook adds a guidance line, such as how to run the tests, only when the user's prompt contains a matching keyword (modify, update, change, fix, add), instead of keeping it in context all the time.

## Sources
- sources/repos/eqtylab__cupcake.md: examples/fixtures/context_injection.rego
- sources/repos/parcadei__Continuous-Claude-v3.md: skill-activation-prompt.ts routes skills by keyword and regex intent patterns and flags ambiguous keywords for the model to check; the 80% fewer false positives claim has no measurement in the repo
- sources/repos/sani903__InteractiveSWEAgents.md: OpenHands microagents load a guidance file when one of its trigger words appears in the user message, case-insensitively; a file with no triggers is always included (unmeasured)

## History
- 2026-11-17 b123: created from the cupcake repo study
- 2026-11-18 b148: Sources line from the Continuous-Claude-v3 repo study
- 2026-11-18 f-b153: Sources line from the InteractiveSWEAgents repo study, moved from memory-timing-schedule (verifier b153, log 20440); statement unchanged
