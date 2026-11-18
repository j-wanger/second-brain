---
name: Charge harness errors to the harness; exclude infra errors with counts
aliases: [separate termination, grade and side-effect fields]
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Record termination, grade and side effects as separate fields. A harness error counts against the harness, while model and infrastructure errors are excluded with their counts published.

## Sources
- notes/items/gh-garrytan-g-harness-evals.md: trial contract: frozen manifest, agent and grader in separate containers
- notes/items/arxiv-org-abs-2510-11977.md: agent-failed versus environment-failed is tagged before credit or blame; about 40% of failures were environment barriers
- notes/items/arxiv-org-abs-2609-11987.md: each run appends a ledger row with end reason and grade "ungraded" until a separate offline oracle fills it
- notes/items/arxiv-org-abs-2610-04433.md: record why each trial ended (pass, model stop, output cut, overflow, step cap, wall clock, infra) and hold caps equal across arms
- notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md: an infrastructure-error episode makes its rows invalid, not zero
- notes/items/gh-human-agent-society-reef.md: pairs where either run failed for environment reasons are dropped; the note adds they should be counted
- notes/items/neurips-cc-virtual-2026-168270.md: proposed after an audit: outcome, conditions, delegated work and termination cause as separate fields
- notes/items/gh-skylenage-ai-swe-ci.md: SWE-CI counts a round with pytest returncode above 1 as 0 passed and pads short runs, mixing harness and agent failure (the case this avoids)
- sources/repos/YangzeLiu__what-does-a-harness-buy.md: a trial lost to one of 14 infrastructure exception types is void and leaves the denominator; a step or time-limit ending scores as a failure; retries prefer a usable trial
- sources/repos/facebookresearch__swe-sweep.md: test.sh treats a missing patch in the verifier as a harness failure, not an empty diff, and writes grader_failed when its interpreter is missing
- sources/repos/malusamayo__CRBugBench.md: summarize.py counts a trial with an agent error or no score as not detected (the case to avoid)

## History
- 2026-11-16 b9: created from g-harness-evals
- 2026-11-16 b16: Sources line from the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 b18: Sources line from Harness or Model?; statement unchanged
- 2026-11-16 b18: Sources line from What Does a Harness Buy?; statement unchanged
- 2026-11-16 b21: Sources line from DSH harness evolution; statement unchanged
- 2026-11-16 b21: Sources line from Reef; statement unchanged
- 2026-11-16 b24: gained a Sources line from the fresh-flags audit; three glosses shortened for room, content kept
- 2026-11-16 b53: Sources line from the SWE-CI repo
- 2026-11-17 b108: Sources line from the paper's data repo
- 2026-11-17 b125: Sources line added from the SWE-sweep repo study
