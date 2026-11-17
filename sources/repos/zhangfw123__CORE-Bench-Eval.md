---
repo: zhangfw123__CORE-Bench-Eval
url: https://github.com/zhangfw123/CORE-Bench-Eval
commit: 5d00cdcaade77796fa6e5ac4852404002029c00a
studied: 2026-11-16
files_read: [README.md, collect_results/README.md, instruction/C2LLM_instruction.json, instruction/task_prompts_multilingual.json, src/tasks/core_bench_rewrite_tasks.py, src/tasks/core_bench_level3_tasks.py]
---
Evaluation toolkit (MTEB-based, dense and BM25) for CORE-Bench, a code-retrieval benchmark framed as finding the repository context a coding agent should inspect for a development request. The repo holds no reported scores; results live in the paper.

## Items

### 1. instance: code retrieval for coding agents is scored on requirement-driven repository search at two depths, edit locations and broader context (tests, docs, config), not snippet-to-function matching (unmeasured)
file: `README.md`
> CORE-Bench studies code retrieval as **requirement-driven repository search**. Given a bug report, feature request, refactoring request, or other development query, a retriever must identify the code and repository context that a coding agent should inspect. This setting is broader than conventional docstring-to-function or isolated snippet retrieval because it uses concrete repository states, multiple relevant locations, long code chunks, and dense in-repository distractors.
file: `README.md`
> | Level-3: Broader Context Retrieval | Retrieve auxiliary code, tests, documentation, configuration, and other context needed to complete the change | 97 repositories; 2,580 queries; 2,609,581 chunks |
