---
repo: TianyuCodings__JevHarness
url: https://github.com/TianyuCodings/JevHarness
commit: d7676033c34c0e5636829b769d3641a2e61580f1
studied: 2026-11-16
files_read: [README.md, docs/jev-example.md, docs/task-authoring.md, skills/jev-harness/SKILL.md, auto_jev/reflection.py, auto_jev/trace_codec.py, auto_jev/evolution.py, auto_jev/python_nodes.py]
---
JevHarness has a strong LLM author a task-specific decision harness (code nodes plus structured questions to a small, fast judgment model, "Jev") as a validated DAG spec, optionally evolves it with GEPA-style reflection on full trajectories and rewards, then freezes it so runtime decisions need no authoring LLM.

## Items

### 1. idea: Spend deep LLM reasoning at development time to write explicit harness code and questions, then freeze it; at runtime code computes facts and a cheap fast judge model makes the remaining fuzzy decisions.
file: `README.md`
> **Reason deeply during development. Freeze the strategy. Let Jev make fast, fuzzy decisions.**
file: `README.md`
> The harness preserves the LLM's reasoning strategy in explicit code, features, state, instructions, criteria, and control flow. Code computes useful facts; Jev makes **fuzzy, context-sensitive decisions** from those facts. The authoring LLM can revise the harness and its memory during development. Once the selected harness is frozen, its code and Jev calls execute without the authoring LLM on every decision.

### 2. finding: On a Pokémon battle task, 5 reflection rounds raised Eval win rate from 25% (3/12) to 75% (9/12); the retained best harness was the round-3 candidate.
file: `README.md`
> **Pokémon result: after 5 reflection rounds, the selected harness improved Eval win rate from 25% (3/12) to 75% (9/12).** The search retained the round-3 candidate as its best harness; Eval was used for selection.
file: `README.md`
> The reported improvement is an example result on the selection Eval set, not an independent estimate of performance on unseen games. The page shows Train/Eval only, distinguishes sampled training coverage, and includes rejected proposals.
limits: 12 Eval games; Eval was also the selection set, so authors state it is not an independent estimate on unseen games; single run.

### 3. finding: The frozen harness made a full decision in 568 ms median (657 ms P95, 113 decisions) versus 678 ms median (1,495 ms P95) for the initial harness; single Jev requests took 269 ms median.
file: `README.md`
> | Initial harness: full decision | 678 ms | 1,495 ms | 238 decisions |
> | Selected harness: full decision | **568 ms** | **657 ms** | 113 decisions |
> | Selected harness: individual Jev request | **269 ms** | **348 ms** | 226 requests |
file: `README.md`
> These observations are not a controlled speed comparison; this experiment did not benchmark an LLM making every runtime decision.
limits: recorded successful timings from 12 Eval games per harness, cache misses only; authors state it is not a controlled speed comparison and no every-step-LLM baseline was run.

### 4. technique: Reflection input is the complete trajectories of selected episodes, archived to disk before a byte-cap check (default 1_000_000 bytes); over-cap input raises an error with no truncation and no model call.
file: `auto_jev/reflection.py`
> DEFAULT_MAX_PROMPT_BYTES = 1_000_000
file: `auto_jev/reflection.py`
>         # Keep arbitrary task trajectory fields; no sampling, summarization or slicing.
file: `auto_jev/reflection.py`
>     if len(encoded) > limit:
>         raise ReflectionContextError(f'Full reflection input is {len(encoded)} bytes, exceeding max_prompt_bytes={limit}; '
>                                      f'no text was truncated and no model was called. Complete input: {relative}')

### 5. technique: Lossless trace compression for the reflector: repeated JSON containers and strings of 80+ chars are interned into an object pool referenced by {"$ref": N}, with an in-band guide telling the model how to resolve refs.
file: `auto_jev/trace_codec.py`
> def pack_json(value):
>     """Intern containers and long text; retain all numbers, fields and records."""
file: `auto_jev/trace_codec.py`
>         elif isinstance(item, str) and len(item) >= 80:
file: `auto_jev/trace_codec.py`
>     'This is the COMPLETE training feedback, represented without loss. '
>     'Resolve every {"$ref": N} using objects[N]. Each object is [kind, value]: '

### 6. technique: Harness evolution uses GEPA with an instance-level frontier, strict-improvement acceptance on a shared parent/child training batch, and full validation of accepted candidates; the reflector is told outcomes are hindsight and not to change evaluator or model.
file: `auto_jev/evolution.py`
>             frontier_type='instance',module_selector='all',skip_perfect_score=skip_perfect_score,perfect_score=1.0,acceptance_criterion='strict_improvement',
>             val_evaluation_policy='full_eval',use_merge=False,cache_evaluation=False,max_metric_calls=max_metric_calls,
file: `auto_jev/evolution.py`
> Training episode outcomes are hindsight feedback, never runtime observations. Do not change the Jev model, task contracts or evaluator.

### 7. instance: The candidate harness is walled off from reward and hidden state: a trusted task adapter owns observations, legal actions, side effects and scoring, so self-modification cannot rewrite its own reward (unmeasured).
file: `README.md`
> The task adapter owns observations, legal actions, side effects, and scoring. The harness owns feature construction, Jev judgments, and decision logic. That boundary makes it possible to change the harness without letting it rewrite its own reward or read hidden task state.
file: `skills/jev-harness/SKILL.md`
> If the task requires Jev in production, enforce that as a candidate constraint before evaluation and freezing; a prompt instruction alone is not enforcement.

### 8. technique: LLM-written Python nodes run only in a macOS sandbox-exec process with fixed limits (65536-byte source, 5 s wall, 2 CPU s, 512 MiB) and no host-exec fallback when the sandbox is unavailable.
file: `auto_jev/python_nodes.py`
> """Functional Python in a fresh macOS OS sandbox; no host execution fallback."""
file: `auto_jev/python_nodes.py`
> SOURCE_BYTES = 65536
> AST_NODES = 10000
> OUTPUT_BYTES = 1024 * 1024
> INPUT_BYTES = 2 * 1024 * 1024
> WALL_SECONDS = 5
> CPU_SECONDS = 2
> MEMORY_BYTES = 512 * 1024 * 1024
