---
name: "Leave-one-out: \"do not\" rules helped, \"do\" rules hurt a strong agent"
kind: finding
attached_to:
  - {to: match-instruction-form-to-failure, as: evidence+}
---
Leaving out each of 18 rules on 35 tasks, the helpful ones were all "do not" (no unrelated refactor +20.0, no new dependencies +8.6) and the harmful ones all "do" (follow code style -14.3, read test files -14.3); Fisher p=0.029.

## Sources
- notes/items/arxiv-org-abs-2604-11088.md: Exp. 4; one task is 2.9 points; three other "do not" rules were inert or negative; a threshold-free test gives p about 0.13; one model, minimal-patch benchmark
- notes/items/arxiv-org-abs-2610-31715.md: the census cites Zhang et al. reporting that every beneficial rule was a negative constraint (abstract only)

## History
- 2026-11-16 b58: created from "Guardrails Beat Guidance" (arXiv 2604.11088)
- 2026-11-16 b61: Sources line added from the AGENTS.md census
- 2026-11-16 f-b58: moved from scaffolding-expires-with-the-model to match-instruction-form-to-failure (verifier b58, log 8927): one model, no comparison of model strengths; it is a finding on rule form, bans on discrete actions helping and do-directives hurting
