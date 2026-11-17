---
repo: beir-cellar__beir
url: https://github.com/beir-cellar/beir
commit: ef83d29307061c65d04b035b4f4e7c18bd8374af
studied: 2026-11-16
files_read: [README.md, beir/retrieval/evaluation.py, beir/retrieval/custom_metrics.py, beir/reranking/rerank.py, beir/retrieval/search/dense/exact_search.py, beir/generation/generate.py, examples/benchmarking/benchmark_bm25_ce_reranking.py, examples/retrieval/evaluation/late-interaction/README.md]
---
BEIR is a zero-shot information-retrieval benchmark (18 dataset/task combinations) plus a Python harness that runs lexical, dense, sparse and reranking retrievers and scores them with NDCG/MAP/Recall/P@k. Its relevance here is as the measuring stick for the retrieval step that feeds agent context.

## Items

### 1. technique: Two-stage retrieval: a first-stage retriever returns candidates, then only the top_k by first-stage score are re-scored by a cross-encoder over (query, title + text) pairs.
file: `beir/reranking/rerank.py`
> for query_id in results:
>             if len(results[query_id]) > top_k:
>                 for doc_id, _ in sorted(results[query_id].items(), key=lambda item: item[1], reverse=True)[:top_k]:
>                     pair_ids.append([query_id, doc_id])
>                     corpus_text = (corpus[doc_id].get("title", "") + " " + corpus[doc_id].get("text", "")).strip()
>                     sentence_pairs.append([queries[query_id], corpus_text])
file: `examples/benchmarking/benchmark_bm25_ce_reranking.py`
> #### Measure time to rerank top-100 BM25 documents using CE

### 2. technique: Retrieval eval drops any retrieved document whose id equals the query id by default, so a corpus that contains the query itself cannot inflate scores through self-retrieval.
file: `beir/retrieval/evaluation.py`
> "For evaluation, we ignore identical query and document ids (default), please explicitly set ``ignore_identical_ids=False`` to ignore this."
>             )
>             popped = []
>             for qid, rels in results.items():
>                 for pid in list(rels):
>                     if qid == pid:
>                         results[qid].pop(pid)
>                         popped.append(pid)

### 3. technique: Hole@k measures the fraction of top-k retrieved documents that have no relevance judgment at all, exposing how much a score depends on unjudged (possibly relevant) documents.
file: `beir/retrieval/custom_metrics.py`
> hole_docs = [row[0] for row in top_hits[0:k] if row[0] not in annotated_corpus]
>             Hole[f"Hole@{k}"] += len(hole_docs) / k

### 4. technique: Capped recall divides hits by min(number of relevant docs, k), so queries with many relevant docs are not penalised for a small k.
file: `beir/retrieval/custom_metrics.py`
> retrieved_docs = [row[0] for row in top_hits[0:k] if qrels[query_id].get(row[0], 0) > 0]
>             denominator = min(len(query_relevant_docs), k)
>             capped_recall[f"R_cap@{k}"] += len(retrieved_docs) / denominator

### 5. technique: Synthetic evaluation/training data: a generator model writes queries per passage with nucleus sampling and the passage becomes that query's relevant doc (generated qrels).
file: `beir/generation/generate.py`
> logger.info(f"Starting to Generate {ques_per_passage} Questions Per Passage using top-p (nucleus) sampling...")
file: `beir/generation/generate.py`
> qrels_file = os.path.join(output_dir, prefix + "-qrels", "train.tsv")

### 6. idea: Averaging scores from heterogeneous datasets into one number hides model differences; compare models by per-dataset effect sizes instead.
file: `README.md`
> Second, comparisons on BEIR are performed by reducing scores from heterogeneous datasets into a single average that is difficult to interpret. To remedy this, we present meta-analyses focusing on effect sizes across datasets that are able to accurately quantify model differences.
