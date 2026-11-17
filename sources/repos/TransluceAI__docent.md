---
repo: TransluceAI__docent
url: https://github.com/TransluceAI/docent
commit: 01afccc1a78c657f58ca441156dc105e7913a38d
studied: 2026-11-16
files_read: [README.md, docs/index.md, docs/tutorials/search_and_clustering.md, docent_core/docent/ai_tools/rubric/rubric.py, docent/docent/data_models/remove_invalid_citation_ranges.py, docent/docent/data_models/transcript.py, docent/docent/data_models/agent_run.py, docent_core/docent/ai_tools/clustering/cluster_generator.py, docent_core/docent/ai_tools/clustering/multi_round_clustering.py]
---
Docent is a platform for analyzing agent transcripts: LLM judges evaluate user-written rubrics over agent runs, cite evidence in the transcript, and cluster the results to surface behaviors such as environment issues or cheating.

## Items

### 1. technique: Judge citations to transcript text ranges are verified against the exact block text the LLM saw (whitespace-flexible match); ranges that do not occur are downgraded to block-level citations before anything is stored.
file: `docent/docent/data_models/remove_invalid_citation_ranges.py`
>         # Use the same formatting function that generates content for LLMs
>         # This ensures consistent formatting between citation validation and LLM serialization
>         return format_chat_message(
file: `docent/docent/data_models/remove_invalid_citation_ranges.py`
>     # Remove invalid text ranges from citations in the original text
>     modified_text = text
>     for citation in invalid_citations:
>         citation_without_range = f"[T{citation.transcript_idx}B{citation.block_idx}]"
file: `docent/docent/data_models/remove_invalid_citation_ranges.py`
>     Remove invalid citation ranges from chat message/judge result. We do this as a separate step before normal citation parsing.
>     Normal citation parsing happens every time we load chat/results from db,
>     but invalid ranges should never make it to the db.

### 2. technique: Transcripts are rendered with indexed blocks so the judge can cite them inline as [T0B1:<range>]; the prompt demands word-for-word ranges, one citation per bracket, placed right after the supported claim.
file: `docent/docent/data_models/transcript.py`
> - You must include the full content of the text range {RANGE_BEGIN} and {RANGE_END}, EXACTLY as it appears in the transcript, word-for-word, including any markers or punctuation that appear in the middle of the text.
> - Citations must be as specific as possible. This means you should usually cite a specific text range within a block.
file: `docent/docent/data_models/transcript.py`
> - Citations must come immediately after the part of a claim that they support. This may be in the middle of a sentence.
> - Each pair of brackets must contain only one citation. To cite multiple blocks, use multiple pairs of brackets, like [T0B0] [T0B1].

### 3. technique: Rubric judges return JSON validated against a user-editable JSON Schema; a non-standard "citations" keyword on a string field switches on the citation instructions, and outputs failing schema validation are dropped.
file: `docent_core/docent/ai_tools/rubric/rubric.py`
>         if _schema_requests_citations(rubric.output_schema):
>             prompt += (
>                 "For strings which should contain citations (according to the schema) you must also follow these instructions: "
>                 + TEXT_RANGE_CITE_INSTRUCTION
>                 + RUBRIC_RESULT_EXPLANATION_INSTRUCTIONS
>             )
file: `docent_core/docent/ai_tools/rubric/rubric.py`
>     try:
>         jsonschema.validate(output, output_schema)
>     except jsonschema.ValidationError as e:
>         logger.warning(f"Rubric output validation failed: {e}")
>         return None

### 4. technique: Rubric refinement runs the judge in a max-recall mode that surfaces near misses and uncertain cases, so the user sharpens a vague rubric from borderline examples before running a precise judge.
file: `docent_core/docent/ai_tools/rubric/rubric.py`
>     rubric_prompt = RUBRIC_MAX_RECALL_PROMPT if max_recall else RUBRIC_PROMPT
>     result_type = ResultType.NEAR_MISS if max_recall else ResultType.DIRECT_RESULT
file: `docent_core/docent/ai_tools/rubric/rubric.py`
> - Instances that you would consider to match the rubric are excellent choices to show, so you can confirm that the user agrees with your judgments.
> - Instances that you are uncertain about but think could plausibly match are also excellent because the user may find it useful to clarify ambiguous examples and see things that they may not have thought of themselves.

### 5. technique: Agent runs that exceed a token limit are split into chunks of whole transcripts (metadata attached where it fits), and a single over-long transcript is fragmented at token_limit - 50, each chunk labeled as a partial run.
file: `docent/docent/data_models/agent_run.py`
>         # Otherwise, split up the transcript and metadata into chunks
>         else:
>             results: list[str] = []
>             transcript_token_counts = [get_token_count(t) for t in transcript_strs]
>             ranges = group_messages_into_ranges(
>                 transcript_token_counts, metadata_str_tokens, token_limit - 50
>             )
file: `docent/docent/data_models/agent_run.py`
>                         transcript_fragments = t.to_str(
>                             token_limit=token_limit - 50,
>                             use_action_units=not use_blocks,
>                         )

### 6. technique: Behaviors found by judges are clustered by an LLM in rounds: propose clusters, assign items, prune clusters overlapping at 0.4, re-propose on unassigned residuals while avoiding prior centroids, stop when residuals fall below 0.05 of items.
file: `docent_core/docent/ai_tools/clustering/multi_round_clustering.py`
>         clusters = self.prune_clusters_of_high_overlap(clusters, exclusive_threshold=0.4)
file: `docent_core/docent/ai_tools/clustering/multi_round_clustering.py`
>                     f"Specifically focus on the following attribute: {attribute}. In addition, try your best to avoid suggesting things similar to the following list which someone else already suggested: {running_centroids}"
file: `docent_core/docent/ai_tools/clustering/multi_round_clustering.py`
>             if num_rounds == 0 or len(new_residuals) < 0.05 * len(attribs):
file: `docent_core/docent/ai_tools/clustering/cluster_generator.py`
> - Clusters should be mutually exclusive: no two clusters should describe the same thing.
> - Clusters should be as close to collectively exhaustive as possible: ideally, no item should be left out.
