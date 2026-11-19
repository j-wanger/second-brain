---
name: A model that skipped its memory gained when told to read it first
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Sonnet 4.6 often skipped reading its memory folder (reward 0.364); prompting it to read before answering raised reward to 0.641.

## Sources
- notes/items/anthropic-com-research-components-of-agent-memory.md: CL-Bench; model-dependent

## History
- 2026-11-16 b61: created from Anthropic's Components of Agent Memory note
- 2026-11-19 b169: sign on keep-loaded-context-small changed from evidence+ to evidence- (consolidation role flag): memory left to be read on demand was often skipped until a prompt said to read it, which limits moving content out of the loaded set
- 2026-11-19 f-b169: verifier b169 (log 22615): sign on keep-loaded-context-small set to evidence+: the arms are memory available vs prompted to read it, which supports the absorbed small-always-loaded-layer clause that on-request content works only if the agent reliably fetches it
