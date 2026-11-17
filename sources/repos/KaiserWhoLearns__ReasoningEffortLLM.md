---
repo: KaiserWhoLearns__ReasoningEffortLLM
url: https://github.com/KaiserWhoLearns/ReasoningEffortLLM
commit: 6ab9bad224047321a9df22a28278c21e6daedb8a
studied: 2026-11-16
files_read: [README.md, routing/routing.py, routing/make_laddering.py, routing/selection.py, swebench_pro/configs/strip_history.yaml, common/egress_proxy/allowlist.txt, common/sealed_docker.py, behavior/leakage/oracle_hunt.py]
---
Code for a paper measuring the counterfactual effect of every reasoning-effort level for eight models on four benchmarks (AIME 2026, GPQA Diamond, Terminal-Bench 2.1, SWE-Bench Pro), with routing policies, a leakage-corrected SWE-Bench Pro environment and trajectory behavior annotation.

## Items

### 1. finding: Higher reasoning effort is not a superset of lower effort (it fails tasks a lower level solved), and on tasks every level solves the highest level costs up to 42x the lowest.
file: `README.md`
> - **Higher effort is not a superset of lower effort.** It can raise aggregate accuracy, yet it
>   frequently fails tasks that a lower level solved (figure above).
> - **Higher effort overspends on easy tasks.** On tasks every level solves, the highest level
>   costs up to **42×** as much as the lowest.
file: `README.md`
> | Terminal-Bench 2.1 | 89 tasks | harbor + Terminus-2 | 1 per task |
> | SWE-Bench Pro (original and corrected) | 44-instance subset | mini-swe-agent | 1 per instance |
limits: 8 models on 4 benchmarks; Terminal-Bench and SWE-Bench Pro run 1 attempt per task (SWE-Bench Pro a 44-instance subset); AIME 10 and GPQA 4 attempts per item; dollar costs computed from tokens and a fixed price table.

### 2. finding: Starting at the lowest effort and escalating only after a verified failure matched or beat fixed top effort across all models and benchmarks, at lower cost for most proprietary models.
file: `README.md`
> - **Escalate on failure instead.** Starting at the lowest level and escalating only after a
>   verified failure matches or improves on fixed top effort across all models and benchmarks,
>   at lower cost for most proprietary models.
limits: the policy is scored offline from recorded sweeps using the benchmark verdict as the failure signal, so it assumes a reliable verifier; cost advantage holds for most proprietary models, not all.

### 3. technique: Laddering is scored offline from recorded runs: a unit solved at the start level pays that level; a failed unit pays start plus top level and counts as solved if the top level solved it.
file: `routing/make_laddering.py`
> """Naive laddering: run at the lowest effort, and retry a failure once at the highest effort.
file: `routing/make_laddering.py`
> No API calls: every (model, effort, unit) verdict and cost is on disk from the sweeps, so the
> policy is scored from them. A unit the start level resolved is charged that level; a unit it
> failed is charged the start level and the top level, and is resolved if the top level resolved
> it. The pool is the self-router's and the oracle's (`vanilla.pools_for`).

### 4. technique: An oracle router picks, per instance, the cheapest effort level that solved it, as an upper bound on per-instance effort routing; $0-cost instances are treated as crashes and dropped from every level's comparison.
file: `routing/routing.py`
> For each instance the oracle picks the cheapest effort level that resolved it, and if no level
> did, the cheapest level overall. It chooses with the verdict in hand, so it is a bound on what
> per-instance effort routing can save, not a deployable policy.
file: `routing/routing.py`
>         pick = min(candidates, key=lambda e: (costs[e][u], effort_key(e)))

### 5. technique: Self-routing asks the model, before it attempts the task, to choose the lowest reasoning effort it believes will still solve it, replying with a single EFFORT line.
file: `routing/selection.py`
>         "Thinking longer costs more money and more time, and on a hard task it is often what "
>         "makes the difference between solving it and not. Thinking longer on an easy task buys "
>         "nothing. Choose the LOWEST level you believe will still let you solve this particular "

### 6. technique: Leak-proof coding-agent sandbox: replace the repo's git history with one base commit (asserting tree, status and diff unchanged and no unreachable objects) and seal egress to a package-registry allowlist via an internal network plus proxy.
file: `swebench_pro/configs/strip_history.yaml`
>     # No object may exist that the single commit does not reach, so the fix commit cannot be
>     # recovered by `git cat-file`, `git fsck --lost-found` or a stale pack.
file: `common/sealed_docker.py`
> 1. The task container joins an `--internal` Docker network, which has no route off the host:
>    raw IPs, git://, ssh and plain sockets fail, and external DNS does not resolve.
file: `common/egress_proxy/allowlist.txt`
> # Only package registries needed to resolve dependencies belong here. A host that can serve the
> # contents of an arbitrary git repository does not, whatever its primary purpose: in particular

### 7. technique: Reference-fix leakage is detected from agent shell commands in tiers of increasing evidence (history search, shows a commit, shows the gold fix commit, network fetch), splitting commands so a git verb cannot borrow a neighbour's qualifier.
file: `behavior/leakage/oracle_hunt.py`
> Pro instance ids embed the fix commit (`instance_<org>__<repo>-<sha>...`), and the original
> containers keep a git clone that contains it. Commands are split into segments
> (&& / || / ; / | / newline) so a git verb cannot borrow a qualifier from a neighbouring
> command, and each run is classified into tiers of increasing evidence:
file: `behavior/leakage/oracle_hunt.py`
> All tiers are derived from the commands, so they measure attempts, not what the agent
> received.

### 8. finding: At higher effort agents verify their own work more and more often search for solutions instead of working the problem, lengthening trajectories without necessarily changing the outcome.
file: `README.md`
> - **Effort changes how agents work.** At higher effort, agents verify their own work more and
>   more often search for solutions instead of working through the problem, which lengthens
>   trajectories without necessarily changing the outcome.
file: `README.md`
> **Behavior annotation (Act-onomy).** 30 Terminal-Bench tasks and 30 corrected SWE-Bench Pro
> instances are annotated by Claude Sonnet 5 with the Act-onomy skill (vendored in
limits: 30 Terminal-Bench tasks and 30 corrected SWE-Bench Pro instances; annotations made by an LLM (Claude Sonnet 5), not humans; no shares reported in the repo text.
