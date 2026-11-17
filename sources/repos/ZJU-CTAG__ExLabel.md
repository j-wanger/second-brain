---
repo: ZJU-CTAG__ExLabel
url: https://github.com/ZJU-CTAG/ExLabel
commit: cef7b443ce2f991f721f1975d266e286b911c1b2
studied: 2026-11-16
files_read: [README.md, config.yaml, scripts/run_ablation.sh, core/labeller/base.py, core/labeller/issue_labeller.py, core/knowledge/knowledge_base.py, core/agent/agent.py, core/prompts/issue_labeller/experience_system.md, core/prompts/issue_labeller/failed_experience_system.md, core/prompts/issue_labeller/successful_experience_system.md, core/prompts/issue_labeller/rerank_system_topk.md, core/prompts/issue_labeller/issue_extraction_system.md, core/prompts/issue_labeller/eval_kb_system_topk.md, core/prompts/test_labeller/issue_extraction_system.md]
---
An LLM labeller for SWE datasets (is the issue underspecified, do the tests cover it) that learns from a labelled training split by building a self-curating "experience bank" of reflections, then retrieves and reranks those reflections at inference time. No result numbers are in the repo's text files (an Appendix.pdf ships, not read).

## Items

### 1. technique: Experience memory is built from graded attempts: predict, compare to the human label, then have an LLM write a success or failure reflection (perspective, experience, mistakes) keyed by an abstract query.
file: `core/labeller/issue_labeller.py`
> is_correct = prediction["underspecified"] == sample["underspecified"]
> 
> prompt_type = "successful_experience" if is_correct else "failed_experience"
file: `core/prompts/issue_labeller/failed_experience_system.md`
> Your task is to extract reflections from this failed evaluation:
> 1. **perspective** - how should the problem statement have been correctly understood according to the human annotation
> 2. **mistakes** - what mistakes were made in the model judgment
> 3. **experience** - abstract reasoning or principles that can guide future judgments on problem statement clarity

### 2. technique: When a retrieved experience was used, the LLM emits a list of insert/modify/delete operations against the bank instead of always appending, so memory is refined, replaced or pruned as new cases arrive.
file: `core/prompts/issue_labeller/experience_system.md`
> Your task is to generate a list of operations to update the experience knowledge base based on the Previous model judgment:
file: `core/prompts/issue_labeller/experience_system.md`
> 3. **delete** - Remove an existing experience entry when:
>    - The current case contradicts or invalidates a previous experience
>    - An experience is found to be misleading or incorrect
file: `core/agent/agent.py`
> elif op_type == "delete":
>             memory_id = operation.get("id")
>             success = await self.delete_memory(memory_id)

### 3. technique: Retrieval keys are LLM-abstracted (issue_type plus short description), scored by 0.5 cosine + 0.5 BM25 after max-normalising each, top 10 candidates, then an LLM reranker picks the top-k to inject.
file: `core/prompts/issue_labeller/issue_extraction_system.md`
> 1. `issue_type`: The generalized error category in the format "<generalized_descriptive_name> Error" (e.g., "SyntaxError", "NullReferenceError") 
file: `core/knowledge/knowledge_base.py`
> VECTOR_WEIGHT = 0.5
>     TEXT_WEIGHT = 0.5
file: `core/knowledge/knowledge_base.py`
> normalized_vector_scores = [s / max_vector_score for s in vector_scores]
>         normalized_bm25_scores = [s / max_bm25_score for s in bm25_scores]
file: `core/labeller/issue_labeller.py`
> lambda: self._retrieve_from_kb(query, top_k=10),

### 4. technique: Rerank candidates are shown to the LLM under spreadsheet-style aliases (A, B, ..., AA) rather than the real IDs, and mapped back after parsing, because short labels are easier for the model to reproduce.
file: `core/labeller/base.py`
> # A, B, ..., Z, AA, AB, ... -- short labels are less error-prone for
>         # an LLM to reproduce than the underlying (often commit-SHA) IDs.

### 5. instance: Reflections are forced to be abstract and code-entity-free so they transfer across tasks rather than memorising one instance (unmeasured).
file: `core/prompts/issue_labeller/experience_system.md`
> - Perspectives and experiences should be abstract and generalizable, not tied to specific code entities
file: `core/prompts/issue_labeller/experience_system.md`
> - Do not mention specific function names, variable names, or string contents from the actual code

### 6. instance: The ablation harness isolates each memory component: no bank, no rerank, masking the experience field, masking the mistakes field, or both (unmeasured in the repo text).
file: `scripts/run_ablation.sh`
> for ablation in disable_kb disable_rerank mask_experience mask_mistakes mask_both; do

### 7. technique: Each pipeline step is wrapped in a retry that re-runs not only on exceptions but on None or empty results (e.g. empty retrieval), treating a malformed LLM output as a retryable failure.
file: `core/labeller/base.py`
> def _needs_retry(result: Any) -> bool:
>             if retry_on_none and result is None:
>                 return True
>             if retry_on_empty and isinstance(result, (list, dict, str)) and len(result) == 0:
>                 return True
>             return False
