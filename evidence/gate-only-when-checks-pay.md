---
name: "Cheap checks in front of an expensive one pay only in some regimes"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea gate-only-when-checks-pay, its lines kept verbatim"
---
It pays only when the expensive check costs much relative to the reward and the cheap checks separate correct from wrong work. Otherwise verify everything, or keep one strong gate.

## Sources

- notes/items/github-blog-changelog-2026-10-14-github-actions-workflow-lockfiles-in-public-pre.md: gh-actions-lock splits an offline coverage check, for commit time, from a network check, for CI (unmeasured)
- notes/items/arxiv-org-abs-2610-25525.md: StopLoss states this break-even inequality as the test a cheap early-stop monitor must pass, judged on offline replay
- notes/items/arxiv-org-abs-2607-13104.md: the survey lists gating expensive model-based evaluations behind cheap invariant checks as an open problem for resource-limited self-improvement (unmeasured)
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: cheap evidence-preservation screens run before paid end-to-end runs, as necessary but not sufficient; they found the pipe-corruption class first (unmeasured)
- sources/repos/TIGER-AI-Lab__StopLoss.md: the project homepage states the inequality g > m + r and adds that a small monitor keeps m small
- notes/items/arxiv-org-abs-2609-02783.md: EarlyEval halts eval runs once a prefix predicts pass or fail, for relative comparison during development; final scores still need full runs
- notes/items/arxiv-org-abs-2405-15842.md: a code-completion cascade accepts a smaller model's answer when its self-test score clears a threshold and escalates otherwise, buying cost-accuracy points from black-box outputs
- notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: CI-only tests run before submit only on request, failure summaries print the footer that enables them, and 'Mega CQ' runs everything for risky changes (unmeasured)
- notes/items/arxiv-org-abs-2610-15964.md: TeSearch generates a small mutation-strong suite per module as the cheap keep-or-reject gate for a self-evolving agent's harness rewrites, in place of slow, noisy agent episodes
- notes/items/arxiv-org-abs-2606-24453.md: a belief-tracking controller over noisy critics before an expensive verifier; over a sweep, it, a single public-test gate, or verifying everything each won in a different regime
- bound: notes/items/arxiv-org-abs-2609-02783.md: when a selection rests on a few discordant paired cells, a 3-6% wrong-label rate plus 1-2 pp bias can swamp a small variant effect (the note's inference)
- sources/repos/mozilla__bugbug.md: Hackbot agents run a read-only analysis stage that reaches a verdict, and the costlier fix stage, often on another model, runs only if the verdict warrants it, keeping nothing-to-fix outcomes cheap (unmeasured)
- notes/items/arxiv-org-abs-2607-28871.md: replaying a repair agent's checks on the buggy code cost a median 11 seconds per rollout, 3.3% of wall time, a check cheap enough to run on every rollout ungated (gated and ungated not compared)
## History
- 2026-11-18 c: demoted from idea gate-only-when-checks-pay: "Applied to gating an expensive check with cheaper ones: it pays only when ..." adds a condition to deterministic-baseline-first's "cheap code checks gate the paid model step", which decides the cascade; this bounds when to carry it out.
