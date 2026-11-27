---
name: Agents fix a named defect but rarely notice an unnamed one
aliases: [unstated requirements, latent defects, foresight, list unnamed inputs]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
---
Agents fix a named defect far more often than they notice an unnamed one. Look for consequential cases a task leaves unstated, in proportion to its stakes; asking the builder to list them helped some models, hurt others.

## Implementations
- notes/items/arxiv-org-abs-2611-01181.md: Foresight-SWE scores whether an agent doing an ordinary task also avoids a defect a later fix exposed, and tests a short appended block that has the agent list inputs the description never names
- sources/repos/obra__superpowers.md: a builder check replaces a document reviewer: a fresh subagent who cannot ask the author lists, ranked, only questions where a wrong guess would matter; the design is done when none important remain (unmeasured)
- sources/repos/openai__skills.md: before signing off UI work, the agent maps every requirement, implemented behaviour and planned final claim to a QA check and adds at least 2 off-happy-path scenarios (unmeasured)

## History
- 2026-11-16 f-b52: created (verifier b52, log 7891): no idea covered surfacing unstated requirements by self-check; list-unnamed-inputs-prompt re-homed here from ask-before-acting-when-ambiguous, whose action is raising one question, and told-defects-fixed-unnamed-missed attached as its founding finding
- 2026-11-18 b145: refined with the superpowers repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenAI skills catalog repo study; statement unchanged
- 2026-11-18 c: test-unstated-invariants demoted to technique test-unstated-invariants, attached here (Naming 'unstated invariants' as their own category in a test plan is a specific way to 'list the inputs and cases a task leaves unstated' from surface-unstated-cases-before-done.)
- 2026-11-18 c: find-ambiguity-by-divergent-readings demoted to technique find-ambiguity-by-divergent-readings, attached here (owner accepted in chat 2026-11-18 (consolidation, governing-level test))
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/1 (sources/owner/2026-11-26-walkthrough-verification-1-outcome-and-done.md); reviewer-accepted wording (review/verification-1-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
