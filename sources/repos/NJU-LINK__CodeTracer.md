---
repo: NJU-LINK__CodeTracer
url: https://github.com/NJU-LINK/CodeTracer
commit: 2d302191dd07e7c0c2da6f7a5e9451c7cbb62d34
studied: 2026-11-16
files_read: [README.md, src/codetracer/config/default.yaml, src/codetracer/agents/compact.py, src/codetracer/agents/context.py, src/codetracer/agents/base.py, src/codetracer/services/memory.py, src/codetracer/services/validation.py, src/codetracer/services/complexity.py, src/codetracer/services/cost_tracker.py, src/codetracer/skills/generator.py, src/codetracer/replay/context_inject.py, docs/index.html]
---
CodeTracer is an LLM agent that diagnoses other coding agents' execution trajectories, labelling steps as incorrect or unuseful, with cross-run memory, context compaction and a replay engine that resumes a failed run from the diagnosed breakpoint. The README reports no measured results for the tool itself; it points to a paper and a benchmark dataset (CodeTraceBench).

## Items

### 1. technique: Two-tier compaction: LLM summary (system messages kept, scratchpad stripped) at context window minus 13_000 tokens; after 3 consecutive summary failures, a sliding window drops about 40% of oldest non-system messages in pairs.
file: `src/codetracer/agents/compact.py`
> _DEFAULT_CONTEXT_WINDOW = 128_000
> _DEFAULT_BUFFER_TOKENS = 13_000
> _MAX_CONSECUTIVE_FAILURES = 3
file: `src/codetracer/agents/compact.py`
> def _format_compact_summary(raw: str) -> str:
>     """Strip the <analysis> scratchpad and extract <summary> content."""
file: `src/codetracer/agents/compact.py`
>         # Drop ~40% of oldest non-system messages (at least 2)
>         drop_count = max(2, len(non_system) * 2 // 5)
>         # Ensure we drop in pairs for role alternation
>         drop_count = drop_count + (drop_count % 2)

### 2. technique: Online memory extraction runs in a background thread every 8 steps or 30000 new tokens, asks for only new reusable insights about the agent type (not task-specific), and appends to a per-agent-type markdown file capped at 50_000 characters.
file: `src/codetracer/services/memory.py`
> Do NOT extract:
> - Task-specific details (specific file names, variable names from the task under analysis)
> - Observations that only apply to this particular trajectory
> - Anything already covered in the existing memory below
file: `src/codetracer/services/memory.py`
> _MAX_MEMORY_SIZE = 50_000  # characters
file: `src/codetracer/config/default.yaml`
>   online_step_interval: 8
>   online_token_threshold: 30000

### 3. technique: Analysis strategy adapts to trajectory length: 20 steps or fewer get inspect-every-step instructions, 100 or fewer sample each stage, longer ones deep-dive only around deviations; injected as a system-prompt layer.
file: `src/codetracer/services/complexity.py`
>     if step_count <= 20:
>         tier = "simple"
>         template = _SIMPLE_INSTRUCTIONS
>     elif step_count <= 100:
>         tier = "moderate"
file: `src/codetracer/services/complexity.py`
> Strategy: identify critical decision points first by scanning the tree index.
> Deep-dive ONLY into steps surrounding deviations (incorrect edits, wrong targets, \
> redundant exploration loops). Do not attempt to inspect every step."""

### 4. technique: The system prompt is composed from independent layers (base template, adaptive complexity, output format, cross-trajectory memory, budget), each omitted when empty, while the large trajectory stays on disk for the agent to query by step id.
file: `src/codetracer/agents/context.py`
>         layers = [
>             self._render_base_system(trace_cfg, template_vars),
>             self._render_adaptive_layer(traj_metadata),
>             self._render_profile_instructions(profile),
>             self._render_memory_layer(memory_text),
>             self._render_budget_layer(budget_context),
>         ]
file: `src/codetracer/config/default.yaml`
>     - steps.json: full trajectory (large, query by step_id)

### 5. technique: Unknown log formats are handled by having an LLM write a parser plus SKILL.md, validating it in a subprocess, feeding the error back for up to 3 attempts, and caching the passing skill for reuse.
file: `src/codetracer/skills/generator.py`
>             error = _validate_parser_script(parser_code, run_dir)
>             if error is None:
file: `src/codetracer/skills/generator.py`
>             if attempt < self._max_attempts - 1:
>                 messages.append({"role": "user", "content": self._validation_error_template.format(error=error)})
file: `src/codetracer/config/default.yaml`
>   generator_max_attempts: 3

### 6. technique: Agent output is checked by code against the source trajectory: every labelled step id must exist, required keys must be present, and reward signals must lie in [-1.0, 1.0].
file: `src/codetracer/services/validation.py`
>             if sid not in valid_ids:
>                 errors.append(f"Stage {i}: incorrect step_id {sid} not in trajectory (valid: {min(valid_ids)}-{max(valid_ids)})")
file: `src/codetracer/services/validation.py`
>         if reward is not None and not (-1.0 <= reward <= 1.0):
>             errors.append(f"Entry {i}: reward_signal {reward} out of range [-1.0, 1.0]")

### 7. technique: Replay resumes a failed agent at the diagnosed step with the environment restored, a one-line summary per preceding step (actions cut to 120 characters) and the error analysis injected, and tells it not to repeat earlier commands.
file: `src/codetracer/replay/context_inject.py`
> [Step {{ s.step_id }}] {{ s.action[:120] }}
file: `src/codetracer/replay/context_inject.py`
> The trajectory went wrong at step {{ target_step_id }}.
> You are now at that exact point. The environment has been restored to
> the state right before step {{ target_step_id }} was executed.
file: `src/codetracer/config/default.yaml`
>   max_replay_steps: 30

### 8. instance: Evidence-before-verdict rules for a judge agent (label only steps you inspected, inspect at least 3 spread steps) are stated only in the prompt, not enforced in code (unmeasured).
file: `src/codetracer/config/default.yaml`
>     Anti-cheat rules:
>     - Every labeled step_id MUST have been explicitly inspected in this run
>     - Inspect at least 3 distinct steps spread across the trajectory before finalizing
>     - Do NOT auto-label without evidence
