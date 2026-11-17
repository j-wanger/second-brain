---
repo: xiaowu0162__LongMemEval
url: https://github.com/xiaowu0162/LongMemEval
commit: 9e0b455f4ef0e2ab8f2e582289761153549043fc
studied: 2026-11-16
files_read: [README.md, src/evaluation/evaluate_qa.py, src/generation/run_generation.py, src/retrieval/index_expansion_utils.py, src/index_expansion/temp_query_search_pruning.py, src/index_expansion/batch_expansion_session_userfact.py, src/index_expansion/batch_expansion_session_summ.py, src/index_expansion/batch_expansion_session_keyphrases.py, src/index_expansion/batch_expansion_session_temp_event.py]
---
Benchmark and reference memory systems for long-term memory in chat assistants (ICLR 2025): 500 questions over timestamped multi-session histories, with retrieval, key-expansion, time-aware pruning and reading-strategy baselines. The paper's numbers are not in the repo.

## Items

### 1. instance: Memory benchmark built as needle-in-a-haystack over timestamped chat history, testing five abilities including knowledge updates, temporal reasoning and abstention, with evidence turns labelled for turn- and session-level recall. (unmeasured)
file: `README.md`
> We release 500 high quality questions to test five core long-term memory abilities:
> * Information Extraction
> * Multi-Session Reasoning
> * Knowledge Updates
> * Temporal Reasoning
> * Abstention
file: `README.md`
> For the turns that contain the required evidence, an additional field `has_answer: true` is provided. This label is used for turn-level memory recall accuracy evaluation.

### 2. technique: Chain-of-Note reading: each retrieved session is first passed to the LLM to write question-specific reading notes (or "empty"), and the notes, not raw sessions, are sorted by date and fed to the answerer.
file: `src/generation/run_generation.py`
>         con_prompt = "I will give you a chat history between you and a user, as well as a question from the user. Write reading notes to extract all the relevant user information relevant to answering the answer. If no relevant information is found, just output \"empty\". \n\n\nChat History:\nSession Date: {}\nSession Content:\n{}\n\nQuestion Date: {}\nQuestion: {}\nExtracted note (information relevant to answering the question):"
file: `src/generation/run_generation.py`
>     # sort sessions by their dates
>     retrieved_chunks.sort(key=lambda x: x[0])

### 3. technique: Memory index key expansion: LLM-generated session summaries, keyphrases or user facts are added as separate keys, merged into the original key, or replace it; fact extraction asks for standalone facts with coreference removed.
file: `src/retrieval/index_expansion_utils.py`
>     # merge expansion with the main items
>     if 'separate' in resolution_strategy:
file: `src/retrieval/index_expansion_utils.py`
>                 if 'merge' in resolution_strategy:
>                     for expansion_item in cur_item_expansions:
>                         out_corpus.append(expansion_item + ' ' + existing_corpus[i])
file: `src/index_expansion/batch_expansion_session_userfact.py`
> Put these sentences in a json list, each element being a standalone personal fact about the user. Minimize the coreference across the facts, e.g., replace pronouns with actual entities.

### 4. technique: Time-aware retrieval pruning: a few-shot LLM infers a date range from the question (or N/A); sessions whose extracted dated events fall within the range widened by 2 days stay ranked first, the rest move to the end.
file: `src/index_expansion/temp_query_search_pruning.py`
>     system_prompt = "You will be given a question from a human user asking about some prvious events, as well as the time the question is asked. Infer a potential time range such that the events happening in this range is likely to help to answer the question (a start date and an end date). Write a json dict two fields: \"start\" and \"end\". Write date in the form YYYY/MM/DD. If the question does not have any temporal referencea, do not attempt to guess a time range. Instead, just say N/A."
file: `src/index_expansion/temp_query_search_pruning.py`
>             filter_start_date = increment_date(timerange['start'], -2)
>             filter_end_date = increment_date(timerange['end'], 2)
file: `src/index_expansion/temp_query_search_pruning.py`
>             # we move the filtered out sessions to the end of the ranked items

### 5. technique: Context budget for retrieved memory is model max length minus generation length (500, or 800 with CoT) minus 1000 tokens; the history string is token-truncated to fit.
file: `src/generation/run_generation.py`
>         gen_length = args.gen_length
>         if gen_length is None:
>             gen_length = 500 if not args.cot else 800
>         max_retrieval_length = model_max_length - gen_length - 1000
file: `src/generation/run_generation.py`
>             if len(tokens) > max_retrieval_length:
>                 print('Truncating from {} to {}'.format(len(tokens), max_retrieval_length), flush=True)

### 6. technique: LLM-judge answer checking uses a separate yes/no prompt per question type: tolerate off-by-one day counts for temporal questions, accept stale info alongside the updated answer for knowledge updates, a rubric for preferences, and an unanswerable check for abstention.
file: `src/evaluation/evaluate_qa.py`
> In addition, do not penalize off-by-one errors for the number of days.
file: `src/evaluation/evaluate_qa.py`
> If the response contains some previous information along with an updated answer, the response should be considered as correct as long as the updated answer is the required answer.
file: `src/evaluation/evaluate_qa.py`
>         template = "I will give you an unanswerable question, an explanation, and a response from a model. Please answer yes if the model correctly identifies the question as unanswerable.
