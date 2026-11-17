---
repo: ChenChiShui__selective-skill-invocation
url: https://github.com/ChenChiShui/selective-skill-invocation
commit: 128c58c6b8e814969fc2cc6a674c58da2c59b1cd
studied: 2026-11-16
files_read: [README.md, experiments/engineering_baselines/README.md, experiments/rl_selectivity/README.md, experiments/robustness/README.md, experiments/case_studies/README.md, selskill/prompts/templates.py, bfcl/prompts.py, selskill/envs/skill_manager.py, selskill/scripts/entropy_passK_rollout.py, selskill/scripts/build_entropy_pairs.py, shared/skill_utils.py, train/dataset.py]
---
Code for the paper "Skill or Skip?" (EMNLP 2026 Findings): training small Qwen3 agents with episode- and step-level DPO to decide whether a relevant skill should be invoked at a given step, on ALFWorld and BFCL, with tau-bench and PopQA as out-of-distribution evals.

## Items

### 1. finding: Prompt-only selectivity fixes fail on ALFWorld (128 episodes): strict prompt 71.9%, in-context oracle 71.9%, skip skill 70.3% SR vs RL-Init 75.8% and DPO R3 86.7% at 0.44 skills/episode.
file: `experiments/engineering_baselines/README.md`
> ## Results (paper Table D1, ALFWorld 128 episodes)
>
> | Condition | SR | skill/ep |
> |-----------|-----|---------|
> | RL-Init baseline | 75.8% | 2.55 |
> | Strict Prompt | 71.9% | 1.41 |
> | In-Context Oracle | 71.9% | 0 |
> | Skip Skill | 70.3% | 2.34 |
> | **DPO R3 (ours)** | **86.7%** | **0.44** |
file: `experiments/engineering_baselines/README.md`
> Add a `self_reasoning` skill to the listing with when-to-use:
> "When no other skill is applicable". The model never invokes it (0 calls).
limits: single 128-episode ALFWorld held-out split; models are Qwen3 (README lists 4B/8B/14B; table does not say which size); no seed count stated.

### 2. finding: Rewarding successful skill calls in GRPO backfires: skill/ep rises from 2.55 to 4.16, SR collapses to 49.2%, invocation precision 17.3%; DPO R3 gets 86.7% SR with 97.0% invocation precision.
file: `experiments/rl_selectivity/README.md`
> | GRPO-noskill | 78.9% | 0 | — | — |
> | GRPO-bonus | 49.2% | 4.16 | 91.9% | 17.3% |
> | DPO R3 (ours) | 86.7% | 0.44 | 100.0% | 97.0% |
>
> GRPO-bonus increases skill/ep from 2.55 to 4.16 while SR collapses to 49.2%,
> showing that episode-level reward cannot learn selective invocation.
limits: ALFWorld only (paper Table C1); GRPO-bonus uses skill_success_bonus=1.0; seeds and model size not stated in this file.

### 3. finding: Adding irrelevant skills to the BFCL listing barely moves the trained model: SR 24.2% at 18 skills, 25.4% at 38, 21.4% at 68, with noise-skill invocations at most 5/250 (2.0%).
file: `experiments/robustness/README.md`
> | 18 skills (standard) | 24.2% | — |
> | 28 skills (+10 noise) | 24.2% | 0/301 (0.0%) |
> | 38 skills (+20 noise) | 25.4% | 5/250 (2.0%) |
> | 68 skills (+50 noise) | 21.4% | 0/263 (0.0%) |
limits: one DPO checkpoint on BFCL; noise skills are from unrelated domains (calendar, music, banking), so near-miss distractors are not tested; the 68-skill row shows a drop to 21.4% that the README's "stable at 24–25% up to 38 skills" wording does not cover.

### 4. idea: A relevant skill should still be skipped when its preconditions are unmet or its built-in behavior conflicts with a user-specified constraint; relevance alone is not a trigger.
file: `experiments/case_studies/README.md`
> **Key insight:** Skill relevance alone is insufficient — the model must also check whether the skill's behavior conflicts with user-specified constraints.
file: `experiments/case_studies/README.md`
> **Key insight:** Even a useful skill should be skipped until its preconditions are satisfied. Premature invocation wastes steps and can prevent the agent from ever recovering.

### 5. idea: Episode-level success reward cannot assign credit to individual tool or skill calls, since a run can succeed despite harmful calls; a step-level signal is needed.
file: `experiments/case_studies/README.md`
> **Key insight:** This trajectory receives reward +1 (task success), yet the `heat_object` invocations are clearly harmful. Episode-level outcome reward cannot distinguish "skill helped" from "task succeeded despite the skill" — this is the credit assignment problem at the individual call level that motivates SelSkill's step-level preference signal.

### 6. technique: Step-level preference pairs via entropy-guided branching: from a greedy run pick the top-3 skill-call steps and top-3 action steps by next-token entropy, sample 2 with-skill and 2 skill-blocked branches from each, pair best invoke vs best skip.
file: `selskill/scripts/entropy_passK_rollout.py`
> 2. Select branch points: top-3 Skill call steps by entropy_B
>                        + top-3 Action steps by entropy_A  (up to 6 total)
> 3. For each branch point, sample K=4 trajectories:
>    - 2 invoke branches (with Skill tools, model free to invoke/skip)
>    - 2 skip branches   (without Skill tools, skip_noskill)
> 4. Pair best invoke vs best skip by outcome, build preference pairs
file: `train/dataset.py`
>         - branch_turn_only=True: mask only the branch turn's assistant tokens (most precise, weakest gradient)

### 7. technique: The skill executor checks preconditions before running a workflow skill and returns an actionable error ("Pick up the target object before calling this skill") instead of executing.
file: `selskill/envs/skill_manager.py`
>                 return None, (
>                     f"Precondition not met: {skill_name} requires holding the object first. "
>                     "Pick up the target object before calling this skill."
>                 )

### 8. technique: Skill listing built from each skill file's frontmatter (description plus when-to-use, entries truncated to 500 chars) and re-injected as a system-reminder before each turn; bodies load only on invocation.
file: `bfcl/prompts.py`
>     Build the skill listing injected as a system-reminder before each task turn.
file: `bfcl/prompts.py`
>         entry = f"- {name}: {desc}"
>         if when:
>             entry += f" — {when}"
file: `bfcl/prompts.py`
>         lines.append(entry[:500])
