---
name: Cheap checks in front of an expensive one pay only in some regimes
aliases: [check orchestration, critic gating, verify everything, stop-monitor break-even, An early-stop monitor pays only above its break-even]
kind: tradeoff
parent: deterministic-baseline-first
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: measure-checker-on-a-panel, type: borrows_from, why: "whether a cheap check is worth running depends on how well it separates correct from wrong work, which that idea measures"}
  - {to: match-compute-to-difficulty, type: overlaps, why: "shared: no single way of spending checks or compute wins everywhere; differs: that one picks by task difficulty, this one by verifier cost and critic informativeness"}
status: dropped
demoted_to: gate-only-when-checks-pay
---
Applied to gating an expensive check with cheaper ones: it pays only when the expensive check costs much relative to the reward and the cheap checks separate correct from wrong work. Otherwise verify everything, or keep one strong gate.

## Implementations

- notes/items/github-blog-changelog-2026-10-14-github-actions-workflow-lockfiles-in-public-pre.md: gh-actions-lock splits an offline coverage check, for commit time, from a network check, for CI (unmeasured)
- notes/items/arxiv-org-abs-2607-13104.md: the survey lists gating expensive model-based evaluations behind cheap invariant checks as an open problem for resource-limited self-improvement (unmeasured)
- notes/items/arxiv-org-abs-2405-15842.md: a code-completion cascade accepts a smaller model's answer when its self-test score clears a threshold and escalates otherwise, buying cost-accuracy points from black-box outputs
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: CI-only tests run before submit only on request, failure summaries print the footer that enables them, and 'Mega CQ' runs everything for risky changes (unmeasured)
- notes/items/arxiv-org-abs-2610-15964.md: TeSearch generates a small mutation-strong suite per module as the cheap keep-or-reject gate for a self-evolving agent's harness rewrites, in place of slow, noisy agent episodes
- notes/items/arxiv-org-abs-2606-24453.md: a belief-tracking controller over noisy critics before an expensive verifier; over a sweep, it, a single public-test gate, or verifying everything each won in a different regime
- notes/items/arxiv-org-abs-2607-28871.md: replaying a repair agent's checks on the buggy code cost a median 11 seconds per rollout, 3.3% of wall time, a check cheap enough to run on every rollout ungated (gated and ungated not compared)
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: cheap evidence-preservation screens run before paid end-to-end runs, as necessary but not sufficient; they found the pipe-corruption class first (unmeasured)
- sources/repos/mozilla__bugbug.md: Hackbot agents run a read-only analysis stage that reaches a verdict, and the costlier fix stage, often on another model, runs only if the verdict warrants it, keeping nothing-to-fix outcomes cheap (unmeasured)
- notes/items/arxiv-org-abs-2610-25525.md: StopLoss states this break-even inequality as the test a cheap early-stop monitor must pass, judged on offline replay
- notes/items/arxiv-org-abs-2609-02783.md: EarlyEval halts eval runs once a prefix predicts pass or fail, for relative comparison during development; final scores still need full runs
- bound: notes/items/arxiv-org-abs-2609-02783.md: when a selection rests on a few discordant paired cells, a 3-6% wrong-label rate plus 1-2 pp bias can swamp a small variant effect (the note's inference)
- sources/repos/TIGER-AI-Lab__StopLoss.md: the project homepage states the inequality g > m + r and adds that a small monitor keeps m small

## History
- 2026-11-16 b42: created from the Bayesian check-orchestration paper as a child of deterministic-baseline-first (adds: the gate pays only under stated cost and informativeness conditions)
- 2026-11-16 f-b43: Chromium CQ opt-in depth line added (verifier b43, missed item); statement unchanged
- 2026-11-16 b51: checklist-before-oracle-call (technique) attached from CoEvoSkills; statement unchanged
- 2026-11-16 b56: refined with TeSearch; statement unchanged; generated-suite-as-rewrite-gate attached
- 2026-11-16 b66: refined with the workflow-lockfiles study; statement unchanged
- 2026-11-16 f-b62: Implementations line from arXiv 2607.28871, moved from the dropped finding replay-on-buggy-code-cheap (verifier b62, log 9529); statement unchanged
- 2026-11-16 b67: refined with the self-improving agents survey; statement unchanged
- 2026-11-17 b71: refined with eslint-plugin-playwright; statement unchanged
- 2026-11-17 b72: refined with the code-model cascade paper; test-gated-cascade-saved-cost and weak-model-code-and-tests-agreed-wrong (evidence+) attached; statement unchanged
- 2026-11-17 f-b71: verifier b71 (log 11021, 11023) and m-b71 (log 11513): eslint-plugin-playwright line moved to keep-detectors-out-of-the-objective; it keeps a quality signal a column, not a gate
- 2026-11-17 b102: refined with the PointFive context-optimization benchmark; statement unchanged
- 2026-11-17 b118: refined with the TeSearch repo; statement unchanged
- 2026-11-17 f-b118: TeSearch repo line removed (verifier b118: the arxiv 2610.15964 note line already records the same gate); statement unchanged
- 2026-11-18 b143: refined with the bugbug repo study; statement unchanged
- 2026-11-18 c: merged in early-stop-pays-above-break-even (Same break-even rule: "pays only when the execution it avoids exceeds the monitor's own cost plus the successes it wrongly kills" is gate-only-when-checks-pay's "pays only when the expensive check costs much ... and the cheap checks separate correct from wrong work", with a run monitor as the cheap check.)
- 2026-11-18 c: demoted to technique gate-only-when-checks-pay on deterministic-baseline-first: "Applied to gating an expensive check with cheaper ones: it pays only when ..." adds a condition to deterministic-baseline-first's "cheap code checks gate the paid model step", which decides the cascade; this bounds when to carry it out.
