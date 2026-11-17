---
repo: sentient-agi__EvoSkill
url: https://github.com/sentient-agi/EvoSkill
commit: 36f6f04952293d7054145550c2b9f0b0411bff1c
studied: 2026-11-16
files_read: [README.md, docs/architecture.md, docs/evaluation.md, src/feedback_descent.py, src/loop/runner.py, src/loop/helpers.py, src/cache/run_cache.py, src/agent_profiles/skill_proposer/prompt.py]
---
EvoSkill is a loop that improves a coding agent's skills or system prompt from its benchmark failures: a proposer agent reads failure traces, a generator agent writes the skill or prompt change, and the variant is kept only if it scores well on a held-out set, with every variant stored as a git branch.

## Items

### 1. technique: Failures come from a training sample; each child program is scored on a separate validation set the proposer never sees, and kept only if it enters a top-N frontier of git branches; else discarded.
file: `src/loop/runner.py`
> status = "[OK]" if avg_score >= 0.8 else "[FAIL]"
file: `src/loop/runner.py`
> child_score = await self._evaluate(self.val_data)  # accumulates to self._iter_cost
>
>                 # Update frontier or discard
>                 added = self.manager.update_frontier(
>                     child_name, child_score, max_size=self.config.frontier_size
>                 )
file: `docs/architecture.md`
> - **Validation set**: Used to test improvements (Step 5). The proposer NEVER sees these.

### 2. technique: Every mutation's outcome (IMPROVED/KEPT/DISCARDED, score and delta vs parent, active skills) is appended to a feedback log that is fed back to the next proposer, which must cite discarded attempts.
file: `src/loop/helpers.py`
>         outcome_section = f"\n**Outcome**: {outcome.upper()}{score_str}"
file: `src/loop/helpers.py`
> 4. Reference any related DISCARDED iterations and explain how your proposal differs
file: `src/agent_profiles/skill_proposer/prompt.py`
> - DON'T ignore previous DISCARDED proposals for the same problem → explain how yours differs

### 3. technique: When the proposer call fails, its context is shrunk in levels: 60k/60k head/tail chars, then 20k/10k with 20 feedback lines and 3 failures, then 5k/2k with 5 lines and 2 failures, then one shortest failure.
file: `src/loop/helpers.py`
>     TRUNCATION_SETTINGS = [
>         (60_000, 60_000, None, None),    # Level 0: full
>         (20_000, 10_000, 20, 3),         # Level 1: moderate
>         (5_000, 2_000, 5, 2),            # Level 2: aggressive
>     ]
file: `src/loop/runner.py`
>             _log("", f"  -> All truncation levels failed, trying single-failure fallback...")
>             single_failure = self._pick_shortest_failure(failures)

### 4. technique: Evaluation results are cached under a hash of only the behavior-affecting files (skills and prompt) plus the question, SDK and model, so metadata edits such as scores do not invalidate the cache.
file: `src/cache/run_cache.py`
>         Only hashes files that actually affect agent behavior:
>         - .claude/skills/** - skill definitions
>         - src/agent_profiles/base_agent/prompt.txt - prompt text
>
>         Excludes metadata files like .claude/program.yaml which contain
>         mutable fields (score, created_at) that don't affect behavior.

### 5. technique: The proposer must first check whether an existing skill should have caught the failure and edit it rather than add a new one, and must generalize across failures instead of fixing one case.
file: `src/loop/helpers.py`
> Analyze the patterns across these failures to identify a GENERAL improvement, not a fix for any single case.
file: `src/agent_profiles/skill_proposer/prompt.py`
> - DON'T propose a new skill if an existing one covers similar ground → propose an EDIT instead
file: `src/agent_profiles/skill_proposer/prompt.py`
> - DON'T create narrow skills that only fix one specific failure → ensure broad applicability

### 6. instance: The abstract Feedback Descent loop clears its failure history when a candidate wins, on the view that old failures no longer apply to a new baseline; the agent loop in runner.py does not do this and keeps appending to one feedback file. (unmeasured)
file: `src/feedback_descent.py`
>             if result.preference_for_candidate:
>                 # Candidate wins: update best and reset feedback history
>                 best = candidate
>                 feedback_history = []
file: `docs/architecture.md`
> **Key insight**: When something works, you forget all the old failures. Why? Because you have a new baseline now — what failed against the old version might not be relevant anymore.
