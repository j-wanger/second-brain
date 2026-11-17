---
name: Knowledge the model does not know it lacks must be pointed to up front
aliases: [stale knowledge never fetched]
kind: principle
parent: small-always-loaded-layer
hubs:
  - {hub: context-budget, role: primary}
  - {hub: missing-information, role: also}
relations:
  - {to: abstain-when-unsupported, type: supports, why: "a model unaware its knowledge changed acts on the old version instead of asking"}
---
Applied to out-of-date knowledge: the model does not know its knowledge is stale, so it never fetches the update on request. Point to it from the always-loaded layer; the gain needs a gap the model does not know.

## Implementations
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: agents kept writing an old framework API; a docs index in the always-loaded file beat an on-request docs skill, and the note limits the gain to knowledge missing from training

## History
- 2026-11-16 b62: created from Vercel's AGENTS.md versus skills post; the parent says on-request fetching must be reliable, this names the case where it fails by mechanism
