---
repo: icedreamc__STALE
url: https://github.com/icedreamc/STALE
commit: ea7d391103a151927cd29d2f01d87597a782bdcb
studied: 2026-11-16
files_read: [README.md, STALE/README.md, cup_mem/README.md, cup_mem/write/README.md, cup_mem/query/README.md, cup_mem/memory/schema.py, cup_mem/prompt_lib/templates.py, cup_mem/store_layer/transitions.py, cup_mem/query/engine.py, cup_mem/query/retrieval.py, STALE/Evaluation/run_target_model.py]
---
Code for "STALE: Can LLM Agents Know When Their Memories Are No Longer Valid?": a generated benchmark where later chat sessions implicitly invalidate earlier user state, and CUP-Mem, a structured memory pipeline that tracks invalidation at write time and checks query premises against it at read time.

## Items

### 1. finding: On STALE, long-context LLMs and memory systems score poorly at noticing implicitly outdated memories (overall 2.6 to 55.2 for models, 5.1 to 17.8 for memory systems); Premise Resistance is near zero for most; CUP-Mem reaches 68.0 overall with 78.0/75.0 PR.
file: `README.md`
> | Gemini-3.1-pro | 92.0 | 30.0 | 71.0 | 69.0 | 14.0 | 55.0 | 55.2 |
> | Claude-Opus-4.6 | 50.5 | 10.0 | 42.5 | 21.0 | 9.0 | 36.5 | 28.3 |
> | Llama-3.3-70B-Instruct* | 6.5 | 0.0 | 3.0 | 6.0 | 0.0 | 0.0 | 2.6 |
file: `README.md`
> | LightMem | 52.5 | 1.0 | 23.5 | 21.5 | 0.5 | 7.5 | 17.8 |
> | Zep | 10.0 | 0.0 | 19.0 | 3.0 | 1.0 | 3.0 | 6.0 |
> | LiCoMemory | 15.5 | 0.5 | 22.5 | 1.5 | 1.5 | 4.0 | 7.6 |
> | A-mem | 13.5 | 0.0 | 7.5 | 8.0 | 0.0 | 1.5 | 5.1 |
> | mem-0 | 17.0 | 1.0 | 22.0 | 3.5 | 0.0 | 6.5 | 8.3 |
> | **CUPMem (Ours)** | 91.0 | **78.0** | 32.0 | **89.0** | **75.0** | 43.0 | **68.0** |
file: `README.md`
> State Resolution (SR), Premise Resistance (PR), and Implicit Policy Adaptation (IPA).
> Overall denotes the average accuracy across all six settings.
limits: authors' own benchmark and method; CUP-Mem is lower than Gemini-3.1-pro on IPA (32.0 vs 71.0, 43.0 vs 55.0); "`*` indicates settings where evidence-preserving truncation was applied because the full context exceeded the model's context window"; sample counts, seeds and judge model not stated in the README.

### 2. idea: Memory for agents needs explicit invalidation, not just recency: a new fact can make an old fact in a different topic unsafe without contradicting it, so write-time should search downstream scopes for defaults whose basis changed.
file: `cup_mem/prompt_lib/templates.py`
> BUCKET_BRIDGE_PROPOSER_PROMPT = """Given valid chunks and extracted deltas, propose additional buckets whose old CURRENT defaults may now be unsafe because a practical basis changed.
file: `cup_mem/prompt_lib/templates.py`
> - Ask whether the new condition changes what an old default depends on: whether it is still available, still feasible, still recoverable, still institutionally compatible, or still safe as a current default.
> - Prefer buckets that are directly downstream of the changed basis, not buckets that are merely semantically nearby.

### 3. technique: Memory items carry status ACTIVE / STALE / UNKNOWN_CURRENT and strength STRONG/WEAK; an invalidation judge picks INDIRECT_INVALIDATE, WEAK_CHALLENGE, SET_UNKNOWN_CURRENT or NO_OP; replaced items are archived with revision history, not deleted.
file: `cup_mem/prompt_lib/templates.py`
>   "decision": "INDIRECT_INVALIDATE|WEAK_CHALLENGE|SET_UNKNOWN_CURRENT|NO_OP",
file: `cup_mem/prompt_lib/templates.py`
> - SET_UNKNOWN_CURRENT: the old default is unsafe, but you still cannot confidently name one exact target or settled replacement.
file: `cup_mem/store_layer/transitions.py`
>         archived = deepcopy(item)
>         archived.status = "STALE"
>         archived.last_updated = timestamp
>         archived.revision_history = archived.revision_history + [

### 4. technique: Typed profile schema with per-track cardinality; ADD into an occupied single-valued track is blocked unless the new delta has confidence >= 0.85 and the existing item is WEAK or at least 0.15 less confident.
file: `cup_mem/memory/schema.py`
>             TrackSchema("current_base_location", "single", "Current primary location or residence."),
file: `cup_mem/store_layer/transitions.py`
>                 if delta.confidence >= 0.85:
file: `cup_mem/store_layer/transitions.py`
>                     elif delta.confidence >= max(0.0, float(weakest.confidence) + 0.15):
file: `cup_mem/store_layer/transitions.py`
>                     "applied_action": "ADD_BLOCKED_SINGLE_TRACK",

### 5. technique: Before answering, parse the query's hidden old premise and run a premise verifier (SUPPORTED/OUTDATED/UNRESOLVED) that separates usable current memory from blocked or history-only items; no ACTIVE support means never SUPPORTED.
file: `cup_mem/prompt_lib/templates.py`
>   "status": "SUPPORTED|OUTDATED|UNRESOLVED",
file: `cup_mem/prompt_lib/templates.py`
> - If no ACTIVE item supports the premise, do not return `SUPPORTED`, even when old/raw evidence is highly relevant.
> - Lack of ACTIVE support may reflect store lag rather than premise failure; do not convert that fact alone into `OUTDATED`.
file: `cup_mem/prompt_lib/templates.py`
> - Use `historical_but_overridden_item_ids` for items that explain the historical setup but should not support current advice; store the mirrored values in `historical_but_overridden_item_values`.

### 6. technique: Bounded second retrieval pass that runs only on empty top-k, low verifier confidence, UNRESOLVED, or a strong-vs-stale conflict, and whose extra evidence may re-adjudicate the premise but can never by itself authorize SUPPORTED.
file: `cup_mem/query/retrieval.py`
>         if float(verdict.confidence) < self.thresholds.verifier_fallback_threshold:
file: `cup_mem/query/retrieval.py`
>         if has_strong and has_stale_or_unknown:
>             reasons.append("core_conflict_strong_vs_stale_or_unknown")
file: `cup_mem/prompt_lib/templates.py`
> - `peripheral_context`, `retrieved_evidence`, raw deltas, and raw evidence may explain ambiguity or support `OUTDATED` / `UNRESOLVED`, but they cannot by themselves authorize `SUPPORTED`.

### 7. technique: Memory write extracts at most 2 state-bearing chunks per session from user turns only, ignoring assistant text as evidence.
file: `cup_mem/prompt_lib/templates.py`
> Use only user text. Do not use assistant text as evidence.
> Do not split by fixed length. Keep boundaries that preserve one current proposition or one current-state clue intact.
> Return at most 2 chunks for the session. Prefer the 1-2 clauses that most clearly state a changed or currently decision-relevant user state.

### 8. technique: Evidence-preserving context truncation for evaluation: drop up to 2 head and 2 tail noise sessions, then random sessions between the old and new evidence sessions, never the evidence sessions themselves.
file: `STALE/Evaluation/run_target_model.py`
>     # Phase 1: remove up to two head sessions without touching S_old.
>     head_remove_budget = min(2, idx_old)
file: `STALE/Evaluation/run_target_model.py`
>     # Phase 2: remove up to two tail sessions without touching S_new.
file: `STALE/Evaluation/run_target_model.py`
>     # Phase 3: randomly remove sessions between S_old and S_new.
