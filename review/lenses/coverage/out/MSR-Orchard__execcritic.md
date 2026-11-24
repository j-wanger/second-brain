---
repo: MSR-Orchard__execcritic
lens: coverage
---
## Items

### technique: ExecCritic's test-generation harness can require the agent's first action to be a grounding_plan with trigger input and expected output; it blocks any bash call or test write made before it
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
