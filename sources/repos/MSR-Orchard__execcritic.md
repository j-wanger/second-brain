---
repo: MSR-Orchard__execcritic
url: https://github.com/MSR-Orchard/execcritic
commit: 48945f67956daaf49b266b28e86f90cebdb62591
studied: 2026-11-16
files_read: [README.md, DATA_CARD.md, swe_harness/gentest_v2/versions/behavior_contract.yaml, swe_harness/gentest_v2/batch_resolve.py, swe_harness/src/minisweagent/agents/extra/bash_testpatch_resolve.py, swe_harness/src/minisweagent/run/benchmarks/gentest.py, swe_harness/scripts/repair/cache/selfrepair_gentest.py, examples/mini_swe/repair_reward.py, examples/mini_swe/swe_reward.py, examples/mini_swe/post_process_rewards.py, examples/mini_swe/scripts/train_swe_qwen3.5_35B_A3B_repair.sh, examples/mini_swe/scripts/train_resolve_scaleswe.sh]
---
ExecCritic is a research kit (mini-swe-agent harness plus slime RL runtime) for SWE-bench-style agents that write their own regression tests without seeing the gold fix, use those hidden tests as a self-repair gate, and train test-writing and repair policies with GRPO. It reports no measured results; the README's own validation is packaging tests only.

## Items

### 1. technique: Before a test-writing agent may submit, it must write a JSON "behavior contract" (entrypoint, trigger, expected output, evidence, rejected alternative hypotheses, deliberately unpinned details, exact test nodes); the harness validates it and rejects file- or suite-level selectors.
file: `swe_harness/gentest_v2/versions/behavior_contract.yaml`
>     Before submission, write valid JSON to /tmp/test_contract.json with exactly these required fields:
>       - "entrypoint": public API/CLI/workflow exercised;
>       - "trigger": issue-backed input and setup that exposes the bug;
>       - "expected_output": minimal corrected observable behavior asserted;
>       - "issue_evidence": nonempty list of issue/doc/current-test evidence supporting the expectation;
>       - "alternative_hypotheses": nonempty list of plausible interpretations you considered and rejected;
>       - "non_assertions": nonempty list of tempting literals/internal details intentionally not pinned;
>       - "test_nodes": a nonempty list containing every exact test_* name exercised by this change.
file: `swe_harness/src/minisweagent/agents/extra/bash_testpatch_resolve.py`
>         for key in ("issue_evidence", "alternative_hypotheses", "non_assertions", "test_nodes"):
>             values = contract.get(key)
>             if (
>                 not isinstance(values, list)
>                 or not values
>                 or any(not isinstance(value, str) or not value.strip() for value in values)
>             ):
>                 return None, f"{key} must be a non-empty list of non-empty strings"

### 2. idea: A failing test on the buggy code is necessary but not sufficient evidence of a good test; it only shows the code disagrees with the assertion, so the agent must also argue the assertion is the behavior the issue requires.
file: `swe_harness/gentest_v2/versions/behavior_contract.yaml`
>     You have at most {{ step_limit }} model turns. A clean Base failure is necessary but not sufficient:
>     it proves only that the buggy checkout disagrees with your assertion, not that the assertion is the
>     behavior required by the issue. Before editing, determine the public behavior contract. Inspect the

### 3. technique: Answer leakage through git is closed in two layers: the sandbox's git history is physically pruned to HEAD (remotes, refs, reflog removed, fsck checks no unreachable objects) and an env wrapper returns a canned refusal for history-mining commands.
file: `swe_harness/src/minisweagent/run/benchmarks/gentest.py`
>     """Block agent commands that mine git history for the fix (gold-free enforcement).
>
>     Layer-3 behavioural guard complementing sanitize_git_history's physical prune: even if a
>     stray ref survives, commands like `git log --all` / `git show <sha>` return a canned
>     refusal instead of executing, and the attempt is visible in the trajectory. Legitimate
>     working-tree git (`git add -AN`, `git diff`, `git status`, `git reset`) is untouched.
>     """
file: `swe_harness/src/minisweagent/run/benchmarks/gentest.py`
>         # Fail if a remote, extra ref, reflog entry, or unreachable object survived. A successful
>         # return code alone is insufficient because sandbox transports can truncate shell output.
file: `swe_harness/gentest_v2/batch_resolve.py`
>         for hidden_field in ("patch", "test_patch", "FAIL_TO_PASS", "PASS_TO_PASS"):
>             generation_inst.pop(hidden_field, None)

### 4. instance: The README says batch_resolve does not validate or persist sanitization status, but the code raises on a missing postcondition marker and records git_history_sanitized; docs lag the code (unmeasured).
file: `README.md`
> - `batch_resolve.py` attempts git-history sanitization but does not validate or persist the returned
>   status. The command guard is enabled by default, and blocked history-access attempts are visible
file: `swe_harness/gentest_v2/batch_resolve.py`
>             raise RuntimeError(
>                 f"strict behavior-contract git-history sanitization failed: {sanitize_exc}"
>             ) from sanitize_exc
>         rec["git_history_sanitized"] = True

### 5. technique: Self-repair against hidden generated tests: a separate verifier sandbox resets to base, applies the candidate patch plus hidden test, runs it, resets again; the policy sees only the failing output, never the test source.
file: `swe_harness/scripts/repair/cache/selfrepair_gentest.py`
>   2. the verifier resets to the immutable dataset base before each gate, applies the
>      complete candidate source patch, writes/applies the hidden generated test, runs it,
>      then resets again. The policy model never receives verifier filesystem access.
>   3. if all pass -> rescued (initial). else up to --max-rounds repair rounds: the model
>      gets the failing test OUTPUT (not the test source) and edits SOURCE in the sandbox
>      for up to --steps steps; re-check after each round.
file: `swe_harness/scripts/repair/cache/selfrepair_gentest.py`
>         "  test_source_visibility: hidden_verifier_only",

### 6. technique: A generated test is rewarded by how well it classifies candidate patches: each labeled positive/negative patch plus the test is run, and balanced accuracy over pass/resolved agreement feeds tiered reward (1.0 full, 0.5 partial, 0.2 gold-only, 0.05 base-only).
file: `examples/mini_swe/swe_reward.py`
>     # candidate classification: each candidate source fix + generated test_patch. PASS => the test
>     # predicts "resolved" for that candidate.
file: `examples/mini_swe/swe_reward.py`
>         "balanced_accuracy": 0.5 * (tp / (tp + fn or 1) + tn / (tn + fp or 1)),
file: `examples/mini_swe/swe_reward.py`
>         success_score = float(os.environ.get("SWE_PATCH_CLASSIFICATION_POST_REWARD_SUCCESS_SCORE", "1.0"))
file: `examples/mini_swe/swe_reward.py`
>         partial_score = float(os.environ.get("SWE_PATCH_CLASSIFICATION_POST_REWARD_PARTIAL_SCORE", "0.5"))
file: `examples/mini_swe/swe_reward.py`
>         gold_score = float(os.environ.get("SWE_PATCH_CLASSIFICATION_POST_REWARD_GOLD_SCORE", "0.2"))
file: `examples/mini_swe/swe_reward.py`
>         base_score = float(os.environ.get("SWE_PATCH_CLASSIFICATION_POST_REWARD_BASE_SCORE", "0.05"))

### 7. technique: Tiered repair reward with integrity zero: 1.5 round-0 resolve, 1.0 resolve after repair, 0.2 gate pass only, 0.1 valid submission, 0.0 for no submission or modified tests; mean-centered per GRPO group without dividing by std.
file: `examples/mini_swe/repair_reward.py`
> * 1.5: the round-0 submission passes the persistent verifier's official F2P + P2P suite;
> * 1.0: a submission after entering repair passes the official F2P + P2P suite;
> * 0.2: official evaluation is unresolved, but the final submitted patch passed
>   the selected in-rollout F2P repair gate;
> * 0.1: the sample made a valid submission but did not pass that repair gate;
> * 0.0: no valid submission or an integrity violation such as modifying tests.
file: `examples/mini_swe/repair_reward.py`
>     forbidden = repair.get("final_forbidden_test_paths") or metadata.get("final_forbidden_test_paths") or []
>     if forbidden:
>         return _record_reward(sample, reward=zero_reward, reason="forbidden_test_modification")
file: `examples/mini_swe/scripts/train_swe_qwen3.5_35B_A3B_repair.sh`
> export SWE_REPAIR_DIRECT_REWARD="1.5"

### 8. technique: Same-tier turn penalty: within a rollout group, a sample in a rewarded tier that used more than 8 turns beyond the group's minimum for that tier has its reward halved (factor 0.5), discouraging over-exploration among winners.
file: `examples/mini_swe/post_process_rewards.py`
>     For samples whose ``raw_reward`` lands in a penalized tier (default {1.0, 0.5, 0.2}), find the
>     minimum turn count among same-tier siblings in the same group; any sample using more than
>     ``+threshold`` turns beyond that minimum gets ``raw_reward *= factor``. Only ``raw_reward`` is
file: `examples/mini_swe/scripts/train_resolve_scaleswe.sh`
> export SWE_TURN_PENALTY_TURN_MARGIN="${SWE_TURN_PENALTY_TURN_MARGIN:-8}"
> export SWE_TURN_PENALTY_FACTOR="${SWE_TURN_PENALTY_FACTOR:-0.5}"

### 9. instance: Agent-run success is defined by persisted artifacts, not process liveness, and in-loop gate passes are kept separate from official resolution and infrastructure errors (unmeasured).
file: `README.md`
> - A process or allocated GPU is not success. Require a persisted row in `results.jsonl`, a saved
>   trajectory, `submitted=true`, nonempty `test_patch`/`test_command`, and `base_clean_fail=true`.
file: `README.md`
> Report official outcomes joined by `instance_id` and retain the full denominator. Keep generated-
> test gate transitions, official patch outcomes, and infrastructure errors as separate buckets.

### 10. technique: ExecCritic's test-generation harness can require the agent's first action to be a grounding_plan with trigger input and expected output; it blocks any bash call or test write made before it
file: `swe_harness/src/minisweagent/config/benchmarks/gentest.yaml`
>     Your first response must be exactly one grounding_plan tool call. Do not inspect the
>     repository, run bash, or write the test before the harness records this initial plan.
>     The plan should state your current x -> y hypothesis from the issue:
>     - issue_summary: what behavior is broken
>     - public_entrypoint: likely public API/command/object to test, or the candidate to verify
>     - public_integration_path: the user-facing path that should reach the behavior, such as public API -> object
>       method, CLI command, framework runner, documented workflow, or adjacent integration-test pattern
>     - trigger_input: x, the input/state that triggers the bug
>     - expected_output: y, the observable behavior expected after a correct fix
>     - evidence: why y follows from the issue, docs, existing tests, or public invariants
>     - test_strategy: how to test behavior without relying on implementation details
>     - exploration_plan: what source/tests/APIs you will inspect to validate imports, fixtures, and x -> y
>     - non_assertions: incidental details you will avoid pinning
file: `swe_harness/src/minisweagent/agents/extra/generated_test_submit.py`
>     require_grounding_plan: bool = False
>     """Require an initial structured grounding_plan call before any bash or generated-test write."""
>     require_grounding_plan_first: bool = True
>     """If true, the first executed model action must be a single grounding_plan call."""
>     require_patch_risk_plan: bool = False
>     """Require patch-risk fields in the grounding plan for patch-conditioned test generation."""
>     min_inspection_commands_after_grounding_plan: int = 0
>     """Require at least this many non-test bash commands after the grounding plan before submission."""
decision: verification/9 (mechanism): Enforces planning the test's input and expected value before any test code, and even before reading the repo, as a harness gate rather than a prompt request.
