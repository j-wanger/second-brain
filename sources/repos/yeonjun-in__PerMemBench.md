---
repo: yeonjun-in__PerMemBench
url: https://github.com/yeonjun-in/PerMemBench
commit: 3b7454ba70e93b3dcbb8a19bef663e59a024c626
studied: 2026-11-16
files_read: [README.md, 6_gating_structure.py, 6_gating_context.py, 6_snapshot_augmentation.py, 7_memory_retention_eval.py, memory_policy.py, memory_bank.py, memory_systems/mem0_system.py]
---
Research code and benchmark (PerMemBench) for personalized long-term memory in agents: synthetic multi-year user histories, session-level "store or skip" gating in front of an unmodified memory system (Mem0), and a fact-retention evaluation under memory budgets.

## Items

### 1. idea: Which sessions are worth storing differs per user; a universal memory-write policy spends a fixed budget on transient sessions and evicts long-horizon context
file: `README.md`
> Existing LLM-based memory systems apply **universal, static policies** that overlook a fundamental reality: the contexts that are worth storing in memory are different across users. This misalignment wastes limited memory budget on transient interactions while failing to preserve critical context for long-horizon tasks.
file: `README.md`
> - Personalization benefits are **most pronounced under tighter memory budgets**, underscoring its critical importance for real-world deployment.

### 2. technique: Session-level storage gate kept outside the memory system: an LLM maintains a structural note (projects vs isolated sessions) updated every 10 sessions; sessions in projects are stored, isolated ones skipped, unclassified default to store
file: `6_gating_structure.py`
> parser.add_argument('--window_k',      type=int, default=10,
file: `6_gating_structure.py`
> 2. Sessions that are self-contained one-off requests (isolated) should go in isolated_sessions.
> 3. You MAY reassign previously isolated sessions into a project if new evidence connects them.
file: `6_gating_structure.py`
> def classify_from_note(note: dict) -> dict[int, bool]:
>     """
>     Return {session_id: memory_required} from personal_note.
>     True if in projects; False if in isolated_sessions.
>     """
file: `6_gating_structure.py`
>         # if not in personal_note yet, default conservatively to True
>         pred_required = classification.get(session_id, True)
Note: the README says the gate predicts "after each session", but the evaluation records are built after the loop from the final note, so earlier sessions are labeled with hindsight from later windows.

### 3. technique: Run the memory system once with no budget and save per-session snapshots, then replay budgets and gating decisions post hoc (skip sessions, evict oldest-first by insert order) to avoid repeated LLM cost
file: `6_snapshot_augmentation.py`
> # Simulate memory system behavior from existing snapshots without re-running the memory system.
> # 
> # **Two interventions:**
> # 1. **Skip sessions** – given a set of session IDs to skip per user, skip that session's memory writes
> # 2. **Entry budget** – cap the memory bank at N entries; when exceeded, evict oldest-first (by `insert_order`)
file: `6_snapshot_augmentation.py`
>         if entry_budget is not None and len(current_bank) > entry_budget:
>             current_bank.sort(key=lambda m: m["insert_order"])
>             overflow = len(current_bank) - entry_budget
>             current_bank = current_bank[overflow:]  # drop oldest

### 4. technique: Memory retention metric: for each ground-truth fact, at every later snapshot retrieve top-k memories by embedding similarity to the fact, ask an LLM a YES/NO containment question, and report retention rate and first failure session
file: `7_memory_retention_eval.py`
> Does the text above contain the core meaning of this fact?
> Answer YES if the fact is clearly expressed (even if worded differently).
> Answer NO if the fact is absent or cannot be inferred from the text.
file: `7_memory_retention_eval.py`
>     write_candidates = retrieve_top_k(fact, memory_texts, embedder, write_top_k)
>     write_evidence   = "\n".join(write_candidates)
>     write_score      = binary_judge(llm_judge, fact, write_evidence)
file: `7_memory_retention_eval.py`
>     retention_rate = sum(writes) / n

### 5. technique: Universal LLM memory-write baseline: per turn decide store, extract 1-3 sentence key facts, score importance 0.0-1.0, consolidate against the top related entry (keep/update/merge), then evict lowest-importance-then-oldest over a token cap
file: `memory_policy.py`
>             # Step 1: decide whether to store
>             should_store = self._decide_store(user_content, agent_content)
file: `memory_policy.py`
> Summarize only the essential information worth remembering into 1-3 concise sentences.
file: `memory_policy.py`
> Score the importance from 0.0 to 1.0:
file: `memory_bank.py`
>             elif strategy == 'importance_based':
>                 # delete oldest among lowest-importance entries
>                 sorted_entries = sorted(
>                     self.entries,
>                     key=lambda e: (e.importance_score, e.timestamp)
>                 )

### 6. technique: Context-aware gate baseline: predict whether the current session needs memory from summaries of the last 5 sessions, then append a short summary of the current one
file: `6_gating_context.py`
> parser.add_argument('--history_k', type=int, default=5, help='Number of past session summaries to include')
file: `6_gating_context.py`
>         # For current-session prediction, use past summaries only.
>         history_for_prompt = summary_memory[-history_k:] if history_k > 0 else []
