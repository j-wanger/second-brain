---
name: "A denser proxy can guide search; acceptance checks the strict requirements"
aliases: [training signal vs promotion metric, dense search signal]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: judge-eval-by-signal-to-noise, type: supports, why: "a valid denser score can raise signal-to-noise, helping the search tell small changes apart"}
---
When the strict metric is too sparse to reward small changes, a denser valid proxy can guide search; check the strict requirements before acceptance, since a proxy gain alone does not meet them.

## Implementations
- notes/items/arxiv-org-abs-2610-12289.md: TestHelix optimised the fail-then-pass rate during search because joint success was too sparse, and scored joint success only at the end (unmeasured)
- notes/items/arxiv-org-abs-2406-10229.md: use a per-item success rate over reruns beside pass or fail, as a tie-breaker, not the promotion rule (inferred from continuous metrics, unmeasured)
- bound: notes/items/testsmells-org.md: syntactic test-smell counts are shaped by ease of detection; some rules penalize good tests (Lazy Test flags many tests of one function), so optimizing on them would push toward fewer, vaguer tests (unmeasured)
- notes/items/arxiv-org-abs-2610-40758.md: check a selection gate can open before relying on it: an exact sign test needs about 5-6 discordant cells all one way, so small binary splits may never fire it (inferred, unmeasured)
- bound: notes/items/testsmells-org.md: syntactic test-smell counts are shaped by ease of detection; some rules penalize good tests (Lazy Test flags many tests of one function), so optimizing on them would push toward fewer, vaguer tests; the detector's 96.5% F-score measures agreement with its own rule definitions, not harm to bug detection (unmeasured)

## History
- 2026-11-16 f-b7: created from evidence/dense-proxy-during-search (b7), which verifier b7 judged a claim about which signal a search climbs, stored as a technique on search-from-an-archive (about drawing parents, not the metric)
- 2026-11-16 b9: binary-score-search-random (evidence+) attached from The Attacker Moves Second; statement unchanged
- 2026-11-16 f-b9: rl-attacker-games-rater (evidence-) attached from The Attacker Moves Second (verifier b9: a dense model rater used as the optimization signal was gamed); statement unchanged
- 2026-11-16 b16: refined with the benchmark-variance study; continuous-metrics-less-noisy (evidence+) attached; statement unchanged
- 2026-11-16 b16: continuous-metric-raises-snr (evidence+) attached and supports relation to judge-eval-by-signal-to-noise, from Signal and Noise; statement unchanged
- 2026-11-16 f-b16: prm-search-exploits-verifier (evidence-) attached from Snell et al. on test-time compute (verifier b16: a dense step reward model optimized during search was exploited on easy questions); statement unchanged
- 2026-11-16 b28: trial-metric-passively-first (technique) attached; statement unchanged
- 2026-11-16 b58: bound added from the testsmells.org catalogue; smell-detector-accuracy-against-own-rules (evidence+) attached; statement unchanged
- 2026-11-16 f-b58: smell-detector-accuracy-against-own-rules detached and dropped (verifier b58, log 8823); its caution folded into the testsmells bound line; statement unchanged
- 2026-11-17 b81: finetune-raised-similarity-cut-coverage (evidence-) attached from the instruction-file template study; statement unchanged, no rewording proposed: it shows a misaligned proxy, a nuance, not a correction
- 2026-11-17 b98: tiered-reward-integrity-zero (technique) attached from the ExecCritic repo; statement unchanged
- 2026-11-17 f-fix-b95: exact-success-hidden-by-mean changed from evidence+ to evidence- (verifier fix-b95, log 14311); the statement's strict-at-the-end clause is what caught the drop, so no rewording proposed
- 2026-11-27 improving-the-harness closeout: relation why (to judge-eval-by-signal-to-noise) revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
- 2026-11-27 p: owner accepted proposal search-on-denser-proxy@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
