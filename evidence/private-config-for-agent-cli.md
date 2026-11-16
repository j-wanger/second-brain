---
name: Run an agent CLI under a private config with the key by reference
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Give the agent CLI a private config folder so user settings, auth and skills are never read; switch off version checks and telemetry; strip managed keys; pass the API key by environment reference, never in argv or on disk.

## Sources
- notes/items/gh-berriai-litellm.md: LiteLLM's pi harness: private PI_CODING_AGENT_DIR, PI_OFFLINE, PI_TELEMETRY=0, key as a reference to an env variable (unmeasured)

## History
- 2026-11-16 b21: created from LiteLLM
- 2026-11-16 f-b21: detached from keep-private-values-out-of-context (verifier b21: the key still sits in the run's environment within the agent's shell; the source keeps it only out of argv and disk)
