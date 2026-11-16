---
name: An internal network whose only hop injects the API keys
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Run agents on an internal network with no internet route, where a gateway is the only reachable hop and injects API keys at request time, so keys never enter the agent container; if setup fails, refuse to spawn.

## Sources
- notes/items/gh-nanocoai-nanoclaw.md: egress-lockdown.ts; the agent runs non-root without NET_ADMIN; no cap-drop flags found (inferred from grep); unmeasured
- notes/items/gh-trailofbits-coop.md: coop's isolated mode boots the VM with no NIC, requires the model proxy and never falls back to direct credentials; request bodies can still leak data

## History
- 2026-11-16 b22: created from a personal chat-agent repo
- 2026-11-16 b24: gained a Sources line from coop
