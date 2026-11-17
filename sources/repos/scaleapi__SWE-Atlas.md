---
repo: scaleapi__SWE-Atlas
url: https://github.com/scaleapi/SWE-Atlas
commit: c6673fe259c3493a2f834266abf63247a5d1507c
studied: 2026-11-16
files_read: [README.md, run_config/common.sh, run_config/pass_k.sh, run_config/oracle.sh, run_config/mswea/qa.yaml, run_config/mswea/rf.yaml, data/qa/task-6905333b74f22949d97ba998/task.toml, data/qa/task-6905333b74f22949d97ba998/instruction.md, data/qa/task-6905333b74f22949d97ba998/tests/system_prompt.txt, data/qa/task-6905333b74f22949d97ba998/tests/user_prompt_template.txt, data/qa/task-6905333b74f22949d97ba998/tests/rubrics.json, data/qa/task-6905333b74f22949d97ba998/tests/evaluate_answer.py, data/qa/task-6905333b74f22949d97ba998/tests/test.sh, data/tw/task-6902ef3ab97fe23e2ad271ee/instruction.md, data/tw/task-6902ef3ab97fe23e2ad271ee/tests/test.sh, data/tw/task-6902ef3ab97fe23e2ad271ee/tests/evaluate_tests.py, data/tw/task-6902ef3ab97fe23e2ad271ee/tests/manifest_system_prompt.txt, data/tw/task-6902ef3ab97fe23e2ad271ee/tests/manifest_user_prompt_template.txt, data/tw/task-6902ef3ab97fe23e2ad271ee/tests/skeleton_code_swap.patch, data/rf/task-69391d8d1ce51c407be1e531/instruction.md, data/rf/task-69391d8d1ce51c407be1e531/tests/test.sh, data/rf/task-69391d8d1ce51c407be1e531/tests/evaluate_rubrics.py, data/rf/task-69391d8d1ce51c407be1e531/tests/master_validator_script.sh, data/rf/task-69391d8d1ce51c407be1e531/tests/config.json, data/rf/task-69391d8d1ce51c407be1e531/tests/rubrics.json]
---
A benchmark for coding agents on three non-issue-resolution lanes (codebase Q&A, test writing, refactoring), packaged as Harbor tasks with per-task Docker images, LLM-judged rubrics and test-based verifiers. The repo holds data and harness only; no scores are reported in it.

## Items

### 1. technique: Rubric grading makes one LLM-judge call per rubric item with a binary YES/NO; negative rubrics are flipped, and a task passes only if every scored must-have item passes (unscored items are excluded).
file: `data/qa/task-6905333b74f22949d97ba998/tests/evaluate_answer.py`
> def _apply_negative_flip(raw_score: Optional[str], rubric_type: str) -> tuple[Optional[str], bool]:
>     if raw_score not in {"0", "1"}:
>         return None, False
>     if "negative" in (rubric_type or "").lower():
>         return ("0" if raw_score == "1" else "1"), True
>     return raw_score, False
file: `data/qa/task-6905333b74f22949d97ba998/tests/evaluate_answer.py`
>     # Pass uses scored must-have rubrics only; unscored are excluded.
>     must_haves = [r for r in results if r["importance"] == "must have"]
>     scored_must_haves = [r for r in must_haves if _is_scored(r["score"])]
>     all_pass = len(scored_must_haves) > 0 and all(str(r["score"]["score"]) == "1" for r in scored_must_haves)
file: `data/qa/task-6905333b74f22949d97ba998/tests/system_prompt.txt`
> So, during grading, your job is to only verify if the response satisfies the rubric criterion statement ("YES") or fails to satisfy it ("NO"). Do not make your own quality judgement about the patch, or whether the behavior described in the rubric criterion is desirable or not.

### 2. technique: Agent-written tests are graded by mutation: the relevant tests must pass on the real code, then all fail after a patch swaps the target function for a "Not implemented" skeleton; an LLM also checks the agent's test manifest against its diff, and reward is the AND of rubrics, manifest and mutation.
file: `data/tw/task-6902ef3ab97fe23e2ad271ee/tests/evaluate_tests.py`
> Runs inside the container after the agent finishes. Evaluates test quality via:
> 1. Rubrics evaluation (LLM grading of test code)
> 2. Manifest correctness (LLM check that manifest matches patch)
> 3. Mutation testing (baseline tests pass, then fail after skeleton swap)
file: `data/tw/task-6902ef3ab97fe23e2ad271ee/tests/skeleton_code_swap.patch`
> +	// TODO: implement
> +	throw new Error( 'Not implemented' );
file: `data/tw/task-6902ef3ab97fe23e2ad271ee/tests/evaluate_tests.py`
>     all_pass_to_fail = len(baseline_relevant_passed) > 0 and len(mutation_not_failed) == 0
file: `data/tw/task-6902ef3ab97fe23e2ad271ee/tests/evaluate_tests.py`
>     overall_pass = rubrics_pass and manifest_pass and mutation_pass

### 3. technique: Refactoring verifier strips the agent's edits to known test files before running hidden tests (anti-cheat), but grades rubrics on the full diff; reward requires no relevant pass-to-fail tests and all must-have rubrics.
file: `data/rf/task-69391d8d1ce51c407be1e531/tests/evaluate_rubrics.py`
> # Grade the FULL agent diff, not the source-only filter — many tasks (esp. Rust)
> # legitimately modify "test files" because tests live inline in source modules.
> # The source-only filter is only used for the test-pass reward (anti-cheat).
file: `data/rf/task-69391d8d1ce51c407be1e531/tests/test.sh`
> overall_pass = (tests_reward >= 1.0) and must_have_pass

### 4. technique: To stop agents looking up reference solutions online, test-writing and refactoring runs restrict the sandbox network to an allowlist plus the agent's API host, and disable the agent's web tools at the harness level.
file: `README.md`
> > **UPDATE:** The SWE Atlas Test Writing (TW) and Refactoring (RF) tasks now run with internet access disabled — agents can reach only an allowlist of select domains (package registries and language toolchains) required to build and run tests, so reference solutions cannot be looked up online.
file: `run_config/pass_k.sh`
>   if [[ "$lane" != qa ]]; then
>     args+=(--allow-agent-host "$HARBOR_AGENT_ALLOWED_HOST")
>     [[ "$AGENT" == claude-code ]] && args+=(--ak disallowed_tools=WebSearch,WebFetch)
>   fi

### 5. technique: The mini-swe-agent scaffold shows command output under 10000 characters in full, and longer output as the first 5000 and last 5000 characters plus an elided-character count and a warning.
file: `run_config/mswea/qa.yaml`
>     {%- if output.output | length < 10000 -%}
file: `run_config/mswea/qa.yaml`
>       "output_head": {{ output.output[:5000] | tojson }},
>       "output_tail": {{ output.output[-5000:] | tojson }},
>       "elided_chars": {{ output.output | length - 10000 }},
>       "warning": "Output too long."

### 6. instance: Agent harness versions are pinned per run because the runner installs the latest agent release otherwise, so benchmark results depend on scaffold version as well as model (unmeasured).
file: `README.md`
> The benchmark is validated on these versions. Harbor installs each agent inside the sandbox at run
> time and takes the latest release unless `--ak version=<x>` is passed, so `run_config/pass_k.sh`
> pins them.
