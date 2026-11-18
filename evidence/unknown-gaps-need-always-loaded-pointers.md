---
name: "Knowledge the model does not know it lacks must be pointed to up front"
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
The model does not know its knowledge is stale, so it often does not fetch the update on request. Point to it from the always-loaded layer; the gain needs a gap the model does not know.

## Sources
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: agents kept writing an old framework API; a docs index in the always-loaded file beat an on-request docs skill, and the note limits the gain to knowledge missing from training
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: a coding agent web-searches its own features and does not check its version; the author asks for bundled harness docs (anecdote)
- sources/repos/aerovato__operator-memory.md: argues a search tool needs the agent to notice missing context and phrase a query, so memory is injected at session start instead (unmeasured)
- sources/repos/vitest-dev__vitest.md: models trained on much Jest code emit jest.fn() for vi.fn(); the guide's remedy is pointing the model at the Vitest API reference or putting it in context (unmeasured)

## History
- 2026-11-18 c: demoted from idea unknown-gaps-need-always-loaded-pointers: 'The model does not know its knowledge is stale, so it often does not fetch the update' is a case of the parent's stated limit 'works only if the agent reliably fetches it'; point-from-the-always-loaded-layer is the parent's own remedy.
