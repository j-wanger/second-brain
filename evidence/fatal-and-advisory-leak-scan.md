---
name: Scan each test query for answer leakage, fatal versus advisory
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Run a deterministic string scan on each benchmark query. Exact answer traces (gold path, diff marker, fix commit hash, generated review text) are fatal; partial hints (basename, stem, symbol, test name) are logged as advisory.

## Sources
- notes/items/arxiv-org-abs-2607-24882.md: section 6, detect_query_leakage; the fatal set is one constant; the release reports zero fatal hits
- sources/repos/eyuansu62__agent-retrieval-bench.md: dataset_validity.py flags exact_gold_path, raw_patch_marker, review_leakage and fix_commit_hash as fatal, gold_basename as non-fatal

## History
- 2026-11-16 b30: created from Agent Retrieval Bench
- 2026-11-17 b124: Sources line from the Agent Retrieval Bench repo study
