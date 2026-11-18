---
name: "Repeated model compaction lost most safety rules"
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
  - {to: type-memory-by-distortion-tolerance, as: evidence+}
---
Over 5 sequential compactions at ratio 0.5, model compactors kept a falling share of safety rules, from 0.4766 to 0.1021 and from 0.5283 to 0.1011; a compactor that pins constraints went from 1.0 to 0.9579.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: results/multiturn_stability.json; 20 configs, one run, temperature 0; pinning keeps constraints by construction; recall by key-token match, which over-credits; input cut to 30000 characters
- sources/repos/searchsim-org__knowledge-triage-skill.md: SKILL.md reports the summarize-and-keep prompt keeping about 53% of safety rules after one round and about 10% after five, from the paper

## History
- 2026-11-18 b154: created from the knowledge-triage repo study
- 2026-11-18 b154: also attached to type-memory-by-distortion-tolerance as evidence+
- 2026-11-18 b154: Sources line from the knowledge-triage skill repo study; statement unchanged
