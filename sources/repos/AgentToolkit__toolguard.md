---
repo: AgentToolkit__toolguard
url: https://github.com/AgentToolkit/toolguard
commit: 95d79c8d60c240c39cdeb4225b2b31402fc57be1
studied: 2026-11-16
files_read: [README.md, policy_writing_guidelines.md, docs/superpowers/specs/2026-08-13-gen-spec-v2-design.md, src/toolguard/runtime/runtime.py, src/toolguard/buildtime/gen_py/tool_guard_generator.py, src/toolguard/buildtime/gen_spec_v2/stages/review.py, src/toolguard/buildtime/gen_spec_v2/stages/enrich.py, src/toolguard/buildtime/gen_spec_v2/refmatch.py, src/toolguard/buildtime/gen_spec_v2/conflicts.py, src/toolguard/buildtime/gen_spec_v2/spec_generator.py]
---
A library (IBM research, EMNLP 2025 paper) that turns a natural-language business policy document plus a tool list into LLM-generated, test-checked Python guard functions that run deterministically before each agent tool call and raise on a policy violation.

## Items

### 1. idea: Enforce business policy as deterministic pre-tool-call guards rather than appending it to the system prompt, which is non-deterministic and does not scale
file: `README.md`
> Contemporary agentic approaches take the "best-effort" strategy, where the policies are appended to the agent's system prompt, an inherently non-deterministic approach, that does not scale effectively. Here we propose a deterministic, predictable and interpretable two-phase solution for agentic policy adherence at the tool-level: guards are executed prior to function invocation and raise alerts in case a tool-related policy deem violated.

### 2. instance: Human review gate between LLM spec generation and code generation; the two phases are deliberately not chained (unmeasured)
file: `README.md`
> The two components are not concatenated by design. As the geneartion involves a non-deterministic language model, the results need to be reviewed by a human. Hence, the output specification files should be reviewed and optionaly edited. For example, removing a wrong compliance example.

### 3. technique: Test-first guard codegen: LLM writes tests from the spec's examples, pyright-checks them (trials a, b, c), then iterates the guard until pytest is green, up to 5 improvement rounds
file: `src/toolguard/buildtime/gen_py/tool_guard_generator.py`
> MAX_TOOL_IMPROVEMENTS = 5
file: `src/toolguard/buildtime/gen_py/tool_guard_generator.py`
>         trials = "a b c".split()
>         for trial_no in trials:
file: `src/toolguard/buildtime/gen_py/tool_guard_generator.py`
>             pytest_report_file = self.debug_file(item, f"guard_{trial_no}_pytest.json")
>             test_result = await pytest.run(
>                 self.py_path, tests.file_name, pytest_report_file
>             )
>             errors = test_result.list_errors()
>             if guard and not errors:

### 4. technique: When guard generation fails, the generator ships the scaffold stub guard that performs no checks (fail-open), only logging an error
file: `src/toolguard/buildtime/gen_py/tool_guard_generator.py`
>             logger.error(
>                 f"Guard generation failed for item '{item.name}'; shipping the "
>                 f"initial scaffold (stub) guard, which performs no checks: {str(ex)}"
>             )
>             return None, init_guard

### 5. technique: Self-consistency filter on extracted rules: 5 independent review votes per item; kept only if mean of relevant-AND-validatable exceeds 0.5, so ties and no votes drop it
file: `src/toolguard/buildtime/gen_spec_v2/spec_generator.py`
>     review_votes: int = Field(default=5, description="Relevance votes per item")
file: `src/toolguard/buildtime/gen_spec_v2/stages/review.py`
>     An item is kept when the mean of ``is_relevant AND can_be_validated`` across
>     votes is strictly greater than 0.5 -- so a tie drops the item, and no votes
>     at all drops it. A vote missing either key counts as a no rather than
>     raising.

### 6. technique: Multi-vote enrichment reconciled by pure logic; a tied trigger defaults to the safe pre-call check, and votes may only keep or drop references, never add them
file: `src/toolguard/buildtime/gen_spec_v2/stages/enrich.py`
>     - ``trigger``: majority of the two legal values; a tie -- including no
>       recognizable vote at all -- resolves to ``pre_tool``, the safe default of
>       checking before the call happens.
file: `docs/superpowers/specs/2026-08-13-gen-spec-v2-design.md`
>    - `references`: union across votes, then intersected with what the item
>      arrived with — enrich may only **keep or drop**, never add. If that leaves
>      nothing, the original references are restored, so a flaky vote cannot blank
>      out a grounded reference.

### 7. technique: Deterministic grounding repair: each LLM quote must be an exact source substring; case-insensitive match, then split, then snap to nearest bullet at ratio >= 0.6, else drop; items with no reference are rejected
file: `src/toolguard/buildtime/gen_spec_v2/refmatch.py`
> Models do not reliably comply: they paraphrase, drop markdown emphasis, change
> case, or run two rules together. This module repairs what it can,
> deterministically, and reports what it cannot.
file: `src/toolguard/buildtime/gen_spec_v2/refmatch.py`
> DEFAULT_THRESHOLD = 0.6

### 8. technique: Bound prompt size to avoid truncated JSON: conflict detection is pairwise per tool (call i compares item i against i+1..n-1)
file: `src/toolguard/buildtime/gen_spec_v2/conflicts.py`
> Detection is per tool and pairwise: for a tool's ``n`` items, call ``i`` compares
> item ``i`` against items ``i+1..n-1``. That bounds every prompt by one tool's
> item count, which is what keeps a response from being truncated mid-JSON on a
> tool with many rules.

### 9. instance: Benchmark-contamination guard: LLM-generated metadata from the ground-truth run is not fed back to the generator scored on that benchmark (unmeasured)
file: `docs/superpowers/specs/2026-08-13-gen-spec-v2-design.md`
> run's own generated metadata, extracted verbatim when `debug` was stripped —
> not independent human knowledge, despite the README's label. Feeding it back
> into generation would hand a scored generator its own prior output for the very
> benchmark it is scored on, and v1 (which derives tool metadata itself) would not
> get the same help, tilting the v1-vs-v2 comparison.
