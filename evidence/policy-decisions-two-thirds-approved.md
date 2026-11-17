---
name: Reviewers approved about two thirds of sandbox policy changes
status: dropped
kind: finding
attached_to:
  - {to: agent-drafts-own-boundary-change, as: evidence+}
---
Over two weeks of one sandbox runtime's opt-out fleet telemetry, about 67% of policy decisions were approved (~16.5k approved, ~8.2k rejected); 4,220,436 actions were denied across 556,389 sandboxes. Agent and mechanical proposals were not separated.

## Sources
- sources/repos/NVIDIA__OpenShell.md: telemetry/2026-08-10.md; aggregate anonymous counts, approximate decision figures

## History
- 2026-11-17 b100: created from the OpenShell repo study
- 2026-11-17 f-b100: dropped (verifier b100, log 14436): fleet approval rates that do not separate agent drafts from mechanical ones say nothing about agent-drafts-own-boundary-change, and per-change policy reviews are not the per-action prompts of approval-prompts-mostly-approved
