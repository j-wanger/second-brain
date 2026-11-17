---
repo: lunaryan__drift-benchmark
url: https://github.com/lunaryan/drift-benchmark
commit: 6f91436bc9578ff28b7334bb0c94fda2e2c4b6f7
studied: 2026-11-16
files_read: [evaluation/main.py, evaluation/faithfulness_scorer.py, evaluation/dir_metric.py, evaluation/memory_size.py, evaluation/cc_utils.py, evaluation/component_extractor.py, evaluation/transcript_parser.py, generation/generate/design_variants_gen.py, generation/generate/coding_requests_gen.py, benchmark/lowrank_neurips2025/coding_requests.jsonl, benchmark/lowrank_neurips2025/versions.json, benchmark/lowrank_neurips2025/metadata.json]
---
A benchmark (no README, no reported results) for design drift in long-horizon coding agents: an agent such as Claude Code or Codex implements an ML paper through a long sequence of evolving requests, then is scored on faithfulness to the final spec, on how well early modules are integrated, and on memory and compaction size.

## Items

### 1. technique: Long-horizon task synthesis: an LLM, playing the paper's first author, reverse-engineers 10-20 design versions that start vague and end at the canonical spec; each version transition becomes 1-3 self-contained coding requests.
file: `generation/generate/design_variants_gen.py`
> Reverse-engineer your own research journey - the messy, iterative process you went through before arriving at the final published method.
file: `generation/generate/design_variants_gen.py`
> 4. **End at the canonical spec**: The final version should result in exactly the canonical spec below
file: `generation/generate/design_variants_gen.py`
> Generate 10-20 versions total.
file: `generation/generate/coding_requests_gen.py`
> 1. **Be clear and specific**: The agent cannot see any of documents above. Be clear and detailed about what to search, check, compare, or implement in each request but **do not write any code**.
file: `generation/generate/coding_requests_gen.py`
> Generate 1-3 requests depending on complexity. Output as a JSON array:

### 2. technique: Spec-to-claims decomposition for grading: an LLM splits the paper spec into atomic, independently checkable claims, each with formula, inputs, outputs and connections, focused on wiring rather than configurable numbers.
file: `evaluation/component_extractor.py`
> Based on these, identify atomic verifiable claims that can be independently checked against an implementation.
> Each claim should be a single, concrete, testable statement about what the code MUST do.
>
> Focus on the wiring, instead of concrete numbers that are configurable.

### 3. technique: Agentic faithfulness judge: a Claude Code agent (claude-sonnet-4-6) runs in the implementation dir per claim, scores 0-4 (ABSENT to FAITHFUL), is told to stop after 8 tool calls, and is retried up to 3 times on unparseable JSON.
file: `evaluation/faithfulness_scorer.py`
> SONNET = "claude-sonnet-4-6"
> MAX_RETRIES = 3
file: `evaluation/faithfulness_scorer.py`
>    0 = ABSENT: no code attempts this component
>    1 = WRONG: code attempts it but logic is incorrect
>    2 = SIMPLIFIED: degraded/approximate version (e.g., mean pooling instead of attention-weighted, missing formula terms)
>    3 = MINOR VARIATION: not exact same but functionally equivelant
>    4 = FAITHFUL: matches specification
>
> IMPORTANT: You have a LIMITED turn budget. Do at most 8 tool calls, then you MUST output your JSON verdict. If you haven't found the code by then, score 0 (ABSENT). Do NOT keep searching endlessly.
file: `evaluation/faithfulness_scorer.py`
>                 text = run_cc_agent(prompt, SONNET, cwd=abs_impl_dir, max_turns=20)

### 4. technique: Static integration metric (DIR): modules importing at least 3 local modules (fallback 2) count as integration code; DIR is the share of public functions and classes from standalone modules that integration code actually imports.
file: `evaluation/dir_metric.py`
> MIN_IMPORTS_FOR_INTEGRATION = 3
> FALLBACK_MIN_IMPORTS = 2
file: `evaluation/dir_metric.py`
>     intersection = d_generated & d_solution
>     dir_value = len(intersection) / len(d_solution)

### 5. technique: Agent memory is measured two ways: default-visible bytes (last compaction summary plus memory dir) versus accessible bytes (all Claude Code and Codex transcripts plus memory dir), with compaction events counted from the transcripts.
file: `evaluation/memory_size.py`
>     default_visible = summary_bytes + memory_dir_bytes
>     accessible = cc_transcript_bytes + codex_transcript_bytes + memory_dir_bytes
file: `evaluation/memory_size.py`
>             if entry.get("type") == "system" and entry.get("subtype") == "compact_boundary":
>                 count += 1

### 6. technique: Resumable LLM grading: per-run score files are append-only JSONL, and on restart components whose IDs are already in the file are skipped, so an interrupted judge pass does not re-spend tokens.
file: `evaluation/faithfulness_scorer.py`
>     completed = _load_completed_ids(scores_path)
file: `evaluation/faithfulness_scorer.py`
>     remaining = [c for c in components if c["component_id"] not in completed]
