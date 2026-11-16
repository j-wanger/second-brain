---
name: Tests behind reliably failed tasks were often narrow or wide
aliases: [narrow tests, wide tests]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Auditing 138 tasks a model reliably failed, reviewers found 49 with narrow tests (checking unstated implementation details) and 26 with wide tests (requiring unrequested features); 59.4% had material flaws in tests or problem text.

## Sources
- notes/items/latent-space-reading-end-swe-bench-verified.md: OpenAI's SWE-bench Verified retirement via a podcast writeup; hand-picked failed subset; counts conflict across sources; the 59.4% figure is from search snippets, unverified
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: OpenAI's own post, read in full via a mirror; narrow 35.5%, wide 18.8%, other 5.1% of the 138; each task reviewed by at least six engineers and flags re-verified by a second team

## History
- 2026-11-16 b9: created from the SWE-bench Verified retirement writeup
- 2026-11-16 b10: Sources line from OpenAI's post; statement now gives the primary source's wording for the 59.4% (material flaws in tests or problem text), which the earlier snippet had as tests rejecting correct code
