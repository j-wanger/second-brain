---
name: "Type-aware compaction kept most constraints at every ratio"
kind: finding
attached_to:
  - {to: type-memory-by-distortion-tolerance, as: evidence+}
  - {to: persist-state-before-context-loss, as: evidence+}
---
Type-aware compaction gave constraint recall of 1.00, 0.95 and 0.80 at 50, 25 and 10% compression and 0.96 over five rounds, against 0.53, 0.39 and 0.24 for the best type-blind compactor.

## Sources
- sources/repos/searchsim-org__knowledge-triage-skill.md: references/operators.md, citing the paper's five public corpora; not reproduced in this repo; the skill was not A/B tested on live sessions; recall by a key-token match that over-credits (key-token-metric-over-credited-preservation)
- conflicts with: cheap-baselines-closed-compaction-gap

## History
- 2026-11-18 b154: created from the knowledge-triage skill repo study
- 2026-11-18 f-b154: conflicts-with line (verifier b154, log 20537): the paper's best type-blind compactor at 0.53 at 50% compression conflicts with the repo's type-blind facility-location selector at 0.9926 at ratio 0.5; statement unchanged
