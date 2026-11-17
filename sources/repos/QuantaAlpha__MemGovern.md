---
repo: QuantaAlpha__MemGovern
url: https://github.com/QuantaAlpha/MemGovern
commit: a8456580a4a6ea8de04755e958875cd549f43845
studied: 2026-11-16
files_read: [README.md, config/dsv31t_agenticMemSearch_1220_13w.yaml, tools/experience_server.py, tools/agentic_rag_server.py, scripts/experience_process.py, tools/exp_search/config.yaml, tools/exp_search/bin/exp_search.py, tools/exp_read/config.yaml, tools/exp_read_filtered/config.yaml, tools/exp_read_filtered/bin/exp_read_filtered.py, tools/experience_subagent/config.yaml, tools/experience_subagent/bin/experience_subagent, tools/review_on_submit_m/README.md]
---
An experience-memory layer for SWE-agent: past GitHub issue/PR/patch triples are distilled by an LLM into generalized "experience cards", indexed in ChromaDB, and exposed to the coding agent as search and read tools during SWE-bench Verified runs.

## Items

### 1. finding: Adding retrievable experience memory raised SWE-bench Verified resolve rate over plain SWE-Agent for all 7 tabled models, from +2.4 (GPT5-Medium, 65.0% to 67.4%) to +9.4 (GPT-4o, 23.2% to 32.6%).
file: `README.md`
> | Model | SWE-Agent | MemGovern (Ours) | Improvement |
> |-------|-----------|------------------|-------------|
> | **Claude-4-Sonnet** | 66.6% | **69.8%** | +3.2 |
> | **GPT5-Medium** | 65.0% | **67.4%** | +2.4 |
> | **DeepSeek-V3.1T** | 62.8% | **65.8%** | +3.0 |
> | **Qwen3-235B** | 47.2% | **55.4%** | +8.2 |
> | **Kimi-K2-Instruct** | 43.8% | **51.8%** | +8.0 |
> | **GPT-4o** | 23.2% | **32.6%** | +9.4 |
> | **GPT-4o-Mini** | 14.0% | **17.2%** | +3.2 |
limits: none stated (no seeds, trial counts or variance given; the figure caption says 9 LLMs but the table lists 7; the gains are larger for weaker models).

### 2. technique: Two-stage memory retrieval: a search tool returns only IDs plus a short bug-description preview, and a separate read tool fetches the full fix experience for one chosen ID, so the agent pays context only for entries it judges relevant.
file: `tools/exp_search/config.yaml`
> Returns a ranked list of candidates. Each candidate contains an `ID` and an `Issue Content` preview.
> Use the `ID` with `exp_read` if you want to inspect the full fix experience.
file: `tools/experience_server.py`
> @app.route('/get_experience', methods=['GET'])
> def get_experience():
> """
> Tool 2 endpoint: Get detailed experience (fix_experience)

### 3. technique: Memories are written as LLM-generated six-field "experience cards" (Problem Summary, Signals, Root Cause, Fix Strategy, Patch Digest, Verification) that must strip repo names, hashes and paths so they transfer across repositories; Signals carries 10-18 retrieval keywords with synonyms.
file: `scripts/experience_process.py`
> EXPERIENCE_CARD_KEYS = ['Problem Summary', 'Signals', 'Root Cause', 'Fix Strategy', 'Patch Digest', 'Verification']
file: `scripts/experience_process.py`
> Global Constraints (apply to ALL fields):\n- Generalizable only: NO repository/user names, commit hashes, URLs, full file paths, exact internal identifiers, or version/build numbers.
file: `scripts/experience_process.py`
> Return 10-18 items; each item is a short keyword or 2-4 word noun phrase (technical terms).

### 4. technique: An LLM relevance gate on memory reads: the read tool pulls the task's problem statement from the environment (the agent cannot supply it), asks a temperature-0 classifier with max_tokens 8 for HELPFUL/NOT_HELPFUL, and returns only `NOT_HELPFUL` when the memory is judged unrelated.
file: `tools/exp_read_filtered/bin/exp_read_filtered.py`
> "You are a strict relevance classifier for software engineering tasks. "
> "Given a SWE problem statement and a candidate fix-experience document, decide if the document could plausibly help solve the problem. "
> "If the document might help, answer HELPFUL. Only answer NOT_HELPFUL if it is clearly unrelated. "
file: `tools/exp_read_filtered/bin/exp_read_filtered.py`
> problem_statement = os.environ.get("PROBLEM_STATEMENT", "")
> if not _llm_says_helpful(problem_statement, fix_experience, unique_id=args.id):
> print("NOT_HELPFUL")

### 5. technique: The task prompt makes memory retrieval optional and agentic: the agent decides when to search, decomposes multi-aspect problems into separate queries, rewrites noisy queries, follows up on terms from hits, and stops at diminishing returns.
file: `config/dsv31t_agenticMemSearch_1220_13w.yaml`
> - **Query decomposition:** If the problem has multiple aspects, split it into several focused queries and search each one.
> - **Query rewrite:** If results are noisy or irrelevant, rewrite queries (synonyms/alternative names, add/remove context, shorten/lengthen, quote exact strings).
> - **Follow-up queries:** Use promising items to derive new terms (project names, function/class names, specific APIs) and run follow-up `exp_search` queries.
file: `config/dsv31t_agenticMemSearch_1220_13w.yaml`
> - Stop retrieval once you have enough reference information or additional rounds yield diminishing returns; then proceed with your own analysis.

### 6. instance: Memory retrieval can also run as a sub-agent that searches and reads past experiences over several rounds and hands back only a compact guidance summary; here it runs on the host, outside the sandbox. (unmeasured)
file: `tools/experience_subagent/config.yaml`
> Run an LLM-driven subagent that iteratively searches and reads historical bug-fix experiences
> (backed by the exp_search/exp_read services) and returns a compact guidance summary.
