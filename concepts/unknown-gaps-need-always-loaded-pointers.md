---
name: Knowledge the model does not know it lacks must be pointed to up front
aliases: [stale knowledge never fetched]
kind: principle
parent: keep-loaded-context-small
hubs:
  - {hub: context-budget, role: primary}
  - {hub: missing-information, role: also}
relations:
  - {to: abstain-when-unsupported, type: supports, why: "a model unaware its knowledge changed acts on the old version instead of asking"}
status: dropped
demoted_to: unknown-gaps-need-always-loaded-pointers
---
Applied to out-of-date knowledge: the model does not know its knowledge is stale, so it often does not fetch the update on request. Point to it from the always-loaded layer; the gain needs a gap the model does not know.

## Implementations
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: agents kept writing an old framework API; a docs index in the always-loaded file beat an on-request docs skill, and the note limits the gain to knowledge missing from training
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: a coding agent web-searches its own features and does not check its version; the author asks for bundled harness docs (anecdote)
- sources/repos/aerovato__operator-memory.md: argues a search tool needs the agent to notice missing context and phrase a query, so memory is injected at session start instead (unmeasured)
- sources/repos/vitest-dev__vitest.md: models trained on much Jest code emit jest.fn() for vi.fn(); the guide's remedy is pointing the model at the Vitest API reference or putting it in context (unmeasured)

## History
- 2026-11-16 b62: created from Vercel's AGENTS.md versus skills post; the parent says on-request fetching must be reliable, this names the case where it fails by mechanism
- 2026-11-16 f-b62: 'never fetches' changed to 'often does not fetch' (verifier b62, log 9602): the skill went uninvoked in 56% of cases, so it was fetched in the rest
- 2026-11-17 b73: refined with the "why are coding agents so dumb" post; statement unchanged
- 2026-11-17 b110: refined with the operator-memory repo study; statement unchanged
- 2026-11-18 b162: refined with the Vitest repo study; statement unchanged
- 2026-11-18 c: demoted to finding unknown-gaps-need-always-loaded-pointers on small-always-loaded-layer: 'The model does not know its knowledge is stale, so it often does not fetch the update' is a case of the parent's stated limit 'works only if the agent reliably fetches it'; point-from-the-always-loaded-layer is the parent's own remedy.
