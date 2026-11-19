---
name: A rule-check tool's compliance headline was scored by the checks it saw in its own loop
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
  - {to: independent-verifier, as: evidence+}
  - {to: refine-to-green-overfits, as: evidence+}
---
A rule-check tool's 88.3% clean-patch headline was scored by the same checks its agent saw in the loop, while baselines faced them after the fact; an independent model critic found 30.1% clean against 29.2% for prompt only.

## Sources
- notes/items/gh-resharma-contextcov.md: paper 4.3 quoted; the critic table was read through a page fetch with one row looking duplicated, so those figures are unverified

## History
- 2026-11-16 b41: created from the ContextCov repo
- 2026-11-19 b169: moved from check-the-scoring-instrument to independent-verifier (consolidation): the headline was scored by the checks the agent itself ran in its loop, and an independent critic found the gain vanished
- 2026-11-19 f-b169: verifier b169 (log 22691): also attached to refine-to-green-overfits (evidence+): the headline was scored by the checks the agent saw in its loop and vanished under an outside critic, the seen-vs-unseen comparison that idea names
