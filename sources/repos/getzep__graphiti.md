---
repo: getzep__graphiti
url: https://github.com/getzep/graphiti
commit: 7e0342a49ce5a04f6415ac2f64ce150bb81b0689
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, AGENTS.md, spec/c2-default-extraction-prompt.md, spec/llm-runtime.md, spec/jev-decision-client.md, spec/openai-decisions-client.md, spec/configurable-prompts.md, mcp_server/docs/cursor_rules.md, tests/evals/eval_e2e_graph_building.py, graphiti_core/helpers.py, graphiti_core/llm_client/client.py, graphiti_core/llm_client/jev_client.py, graphiti_core/llm_client/decision_prompts.py, graphiti_core/prompts/extract_nodes_and_edges.py, graphiti_core/prompts/dedupe_edges.py, graphiti_core/utils/maintenance/dedup_helpers.py, graphiti_core/utils/maintenance/edge_operations.py, graphiti_core/utils/maintenance/temporal_edge_utils.py, graphiti_core/utils/maintenance/attribute_utils.py, graphiti_core/utils/content_chunking.py, graphiti_core/search/search.py, graphiti_core/search/search_utils.py, graphiti_core/search/search_config_recipes.py]
---
Graphiti is a Python framework that turns agent conversations and data ("episodes") into a temporal knowledge graph used as agent memory: LLM extraction of entities and facts, deduplication, bi-temporal fact invalidation, and hybrid (BM25 + embedding + graph traversal) retrieval.

## Items

### 1. finding: A new memory-extraction prompt (C2) raised the under-extraction probe from 333/375 (89%) to 360/375 (96%) runs with a fact, while semantic F1 on golds moved 0.628 to 0.638 (test) and 0.654 to 0.633 (train), within noise.
file: `spec/c2-default-extraction-prompt.md`
> | Extraction golds, test (455 rows), semantic F1 | 0.628 | 0.638 |
> | Extraction golds, train (400 rows), semantic F1 | 0.654 | 0.633 |
> | Under-extraction probe, production request shape, runs with a fact | 333/375 (89%) | 360/375 (96%) |
file: `spec/c2-default-extraction-prompt.md`
> - The noise on the golds is approximately ±0.025 F1. Thus, the golds show no
>   clear gain and no clear loss.
> - All tests used `gpt-6-luna` with no reasoning. No test used another model.
> - The tests used the vendored data sections, not the open-source data
>   sections.
limits: Zep internal evaluation; 455 test rows and 400 train rows, 375 probe runs; gold noise about ±0.025 F1 so golds show no clear gain or loss; only `gpt-6-luna` with no reasoning; vendored data sections, not the open-source ones; yet the prompt ships to all users on all models.

### 2. technique: The extraction system prompt tells the model it is writing an agent's long-term memory whose source will be gone, so every fact must be self-contained: no pronouns, specific details kept, one fact per statement.
file: `graphiti_core/prompts/extract_nodes_and_edges.py`
> _SYSTEM_PROMPT = 'You build the long-term memory of an AI agent. From each conversation you extract the entities and the relationship facts that the agent will need later to answer questions, personalize responses, and continue work. The original conversation will not be available later: only your entities and facts will remain, so each fact must stand alone.'
file: `spec/c2-default-extraction-prompt.md`
> - Self-contained: each fact is one plain sentence that uses entity names (no pronouns), keeps the specific details (numbers, dates, prices, versions, names), and makes sense with no other context.

### 3. technique: Contradicted memory facts are not deleted: the older edge gets invalid_at set to the new fact's valid_at and expired_at set to now, preserving history; a newer-dated candidate instead expires the incoming edge.
file: `graphiti_core/utils/maintenance/edge_operations.py`
> # A candidate that starts later supersedes this edge, so expire this one instead.
file: `graphiti_core/utils/maintenance/edge_operations.py`
>         # New edge invalidates edge
>         elif (
>             edge_valid_at_utc is not None
>             and resolved_edge_valid_at_utc is not None
>             and edge_valid_at_utc < resolved_edge_valid_at_utc
>         ):
>             edge.invalid_at = resolved_edge.valid_at
>             edge.expired_at = edge.expired_at if edge.expired_at is not None else utc_now()
>             invalidated_edges.append(edge)

### 4. technique: Entity dedup runs deterministic passes before any LLM call: exact normalized-name match, then (only for names passing a Shannon-entropy gate) MinHash/LSH with Jaccard >= 0.9; ambiguous or low-entropy names escalate to the LLM.
file: `graphiti_core/utils/maintenance/dedup_helpers.py`
> _NAME_ENTROPY_THRESHOLD = 1.5
> _MIN_NAME_LENGTH = 6
> _MIN_TOKEN_COUNT = 2
> _FUZZY_JACCARD_THRESHOLD = 0.9
file: `graphiti_core/utils/maintenance/dedup_helpers.py`
>     Short or repetitive names yield low
>     entropy, which signals we should defer resolution to the LLM instead of
>     trusting fuzzy similarity.
file: `graphiti_core/utils/maintenance/dedup_helpers.py`
>         if len(existing_matches) > 1:
>             # Ambiguous: multiple candidates share the same normalized name.
>             # Escalate to LLM so it can pick the best match.
>             state.unresolved_indices.append(idx)
>             continue

### 5. technique: Edge dedup skips the LLM when there is nothing to compare or when the normalized fact text and endpoints already exist verbatim; it then only appends episode provenance to the existing edge.
file: `graphiti_core/utils/maintenance/edge_operations.py`
>     # Fast path: if the fact text and endpoints already exist verbatim, reuse the matching edge.
>     normalized_fact = _normalize_string_exact(extracted_edge.fact)
>     for edge in related_edges:
>         if (
>             edge.source_node_uuid == extracted_edge.source_node_uuid
>             and edge.target_node_uuid == extracted_edge.target_node_uuid
>             and _normalize_string_exact(edge.fact) == normalized_fact
>         ):
>             resolved = edge
>             append_episode_provenance(resolved)
>             return resolved, [], None

### 6. technique: The contradiction-judging prompt guards against over-invalidation: contradiction needs explicit evidence the old fact stopped being true, never recency, dates or progress updates alone, with worked duplicate/contradiction/neither examples.
file: `graphiti_core/prompts/dedupe_edges.py`
>             'NEVER mark facts as contradicted unless the new fact explicitly makes the old fact false.',
file: `graphiti_core/prompts/dedupe_edges.py`
>    - Do NOT infer contradiction from recency alone, episode dates, meeting dates, weekly snapshots,
>      section headings such as "updates" or "status changes", or a new event involving the same entities.

### 7. technique: Per-prompt model routing: an LLMRuntime sends only the two dedupe decisions to a probability-returning decision model (duplicate at >= 0.7, contradiction at >= 0.8) while generation prompts stay on a general LLM.
file: `spec/jev-decision-client.md`
> Jev is a decision model. It answers typed questions with probabilities. It
> does not generate text. Use a general LLM as the default model. Route only
> `dedupe_nodes.nodes` and `dedupe_edges.resolve_edge` to Jev.
file: `graphiti_core/llm_client/jev_client.py`
>         duplicate_threshold: float = 0.7,
>         contradiction_threshold: float = 0.8,

### 8. technique: On an input-too-long error the decision client recursively halves the question set, then shrinks the shared state by dropping PREVIOUS MESSAGES and halving CURRENT MESSAGE from the front, and raises if one question still does not fit.
file: `graphiti_core/llm_client/jev_client.py`
>             keys = list(questions)
>             if len(keys) > 1:
>                 middle = len(keys) // 2
file: `graphiti_core/llm_client/decision_prompts.py`
>     """Drop PREVIOUS MESSAGES first, then halve the CURRENT MESSAGE from the front."""
>     prev = tag(state, 'PREVIOUS MESSAGES')
>     if prev and prev.strip() not in ('[]', ''):
>         return state.replace(prev, '[]', 1)
>     cur = tag(state, 'CURRENT MESSAGE')
>     if cur and len(cur) > 2000:
>         return state.replace(cur, '...' + cur[len(cur) // 2 :], 1)
>     return None

### 9. technique: Structured attribute extraction appends a sentinel-guarded system note forbidding the model to copy schema field descriptions into values, and caps free-form string attributes at 250 characters to reject leaked reasoning.
file: `graphiti_core/llm_client/client.py`
>         Customer-supplied entity-type schemas use ``Field(description=...)`` to describe
>         the FORMAT of a value (e.g. "Phone numbers, comma-separated"). Models — across
>         OpenAI, Anthropic, and Gemini — have been observed copying that description text
>         verbatim into the value when no real value exists, or dumping reasoning instead
>         of returning null.
file: `graphiti_core/utils/maintenance/attribute_utils.py`
> DEFAULT_ATTRIBUTE_MAX_LENGTH = 250

### 10. technique: For future-tense facts ("plans to", "will ... by"), valid_at is clamped to the statement's reference time and a soft deadline is not treated as an invalidation time; regexes on the fact text drive it.
file: `graphiti_core/utils/maintenance/temporal_edge_utils.py`
>     For planned/promised/scheduled future facts, ``valid_at`` is the statement's
>     reference time, not the future occurrence or deadline date. The future date
>     remains part of the fact text or typed attributes. ``invalid_at`` is only for
>     facts that stop being true; a soft deadline like "will complete by Friday"
>     is not an invalidation time.

### 11. technique: Memory retrieval fuses BM25 and embedding result lists with reciprocal rank fusion (score 1/(rank+1)), and can expand by breadth-first graph search from the source nodes of the first results.
file: `graphiti_core/search/search_utils.py`
>     scores: dict[str, float] = defaultdict(float)
>     for result in results:
>         for i, uuid in enumerate(result):
>             scores[uuid] += 1 / (i + rank_const)
file: `graphiti_core/search/search.py`
>         if EdgeSearchMethod.bfs in config.search_methods and bfs_origin_node_uuids is None:
>             source_node_uuids = [
>                 edge.source_node_uuid for result in search_results for edge in result
>             ]

### 12. technique: Extraction input is chunked only when it is both large (>= 1000 estimated tokens at 4 chars/token) and entity-dense, since chunking prose loses context; the helper has no caller in graphiti_core at this commit.
file: `graphiti_core/helpers.py`
> # Density-based chunking: only chunk high-density content (many entities per token)
> # This targets the failure case (large entity-dense inputs) while preserving
> # context for prose/narrative content
file: `graphiti_core/helpers.py`
> CHUNK_MIN_TOKENS = int(os.getenv('CHUNK_MIN_TOKENS', 1000))
file: `graphiti_core/utils/content_chunking.py`
> CHARS_PER_TOKEN = 4

### 13. technique: LLM calls retry up to 4 times with random exponential backoff on rate limits, 5xx, empty responses and JSON decode errors, treating malformed structured output as transient.
file: `graphiti_core/llm_client/client.py`
>     if isinstance(exception, RateLimitError | EmptyResponseError | json.decoder.JSONDecodeError):
>         return True
file: `graphiti_core/llm_client/client.py`
>         stop=stop_after_attempt(4),
>         wait=wait_random_exponential(multiplier=10, min=5, max=120),

### 14. instance: Agent memory-use rules shipped for MCP clients tell the agent to search memory before every task and save preferences, procedures and facts immediately, stating only what changed (unmeasured).
file: `mcp_server/docs/cursor_rules.md`
> - **Always search first:** Use the `search_nodes` tool to look for relevant preferences and procedures before beginning work.
file: `mcp_server/docs/cursor_rules.md`
> - **Be explicit if something is an update to existing knowledge.** Only add what's changed or new to the graph.
