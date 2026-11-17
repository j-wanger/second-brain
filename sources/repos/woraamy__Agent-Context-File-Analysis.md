---
repo: woraamy__Agent-Context-File-Analysis
url: https://github.com/woraamy/Agent-Context-File-Analysis
commit: 77b16a9a53c99efcda1c98c98c4afcd807f7227c
studied: 2026-11-16
files_read: [README.md, datasets/README.md, scripts/README.md, scripts/classification/train_gpt.py, manifest_analysis/classification/labels.py, datasets/derived/statistics/label_prevalence_overall.csv, datasets/derived/statistics/label_prevalence_by_source.csv, datasets/derived/statistics/label_significance_results.csv, datasets/derived/statistics/dataset_summary.csv, datasets/derived/statistics/adoption_pairwise_tests.csv, datasets/derived/classification/results/classification_report.txt, datasets/derived/classification/inputs/final_am_classification_3.csv]
---
Replication package for the empirical study "Agent READMEs: An Empirical Study of Context Files for Agentic Coding": it mines GitHub for AGENTS.md, CLAUDE.md and copilot-instructions.md files, their commit histories and readability, and labels their content against a 16-category taxonomy, by hand and with GPT-5.

## Items

### 1. finding: In 332 manually labelled agent context files, the common content is Testing (75.9%), Implementation Details (70.8%) and Architecture (68.1%); Security (14.8%) and Performance (14.5%) are rare.
file: `datasets/derived/statistics/label_prevalence_overall.csv`
> architecture,Architecture,226,68.1
> implementation_details,Implementation Details,235,70.8
file: `datasets/derived/statistics/label_prevalence_overall.csv`
> test,Testing,252,75.9
file: `datasets/derived/statistics/label_prevalence_overall.csv`
> performance,Performance,48,14.5
> security,Security,49,14.8
file: `datasets/derived/classification/results/classification_report.txt`
> Classification report for 332 examples
limits: labelled sample of 332 files (94 AGENTS.md, 118 CLAUDE.md, 120 copilot-instructions); public GitHub repos only; labels from one manual classification sheet.

### 2. finding: CLAUDE.md files include build-and-run commands far more often (85.6%) than AGENTS.md (52.1%) or copilot-instructions (49.2%); the CLAUDE vs Copilot difference has a medium effect (Cliff's d 0.36426553672316386).
file: `datasets/derived/statistics/label_prevalence_by_source.csv`
> agents,build_run,Build and Run,49,94,52.1
file: `datasets/derived/statistics/label_prevalence_by_source.csv`
> claude,build_run,Build and Run,101,118,85.6
file: `datasets/derived/statistics/label_prevalence_by_source.csv`
> copilot-instructions,build_run,Build and Run,59,120,49.2
file: `datasets/derived/statistics/label_significance_results.csv`
> claude vs copilot-instructions,build_run,Build and Run,2.3411396848016712e-09,0.36426553672316386,medium
limits: 94/118/120 files per source; pairwise binary prevalence tests without stated multiple-comparison correction.

### 3. finding: A GPT-5 multi-label classifier of context-file content reached micro F1 0.7925 against human labels on 332 files, with high recall but low precision on AI Integration (0.3286) and poor F1 on Project Management (0.4211).
file: `datasets/derived/classification/results/classification_report.txt`
> Classification report for 332 examples
> System Overview: precision=0.8762 recall=0.9031 f1=0.8894 support=196.0
> AI Integration: precision=0.3286 recall=0.8625 f1=0.4759 support=80.0
file: `datasets/derived/classification/results/classification_report.txt`
> Project Management: precision=0.4000 recall=0.4444 f1=0.4211 support=18.0
file: `datasets/derived/classification/results/classification_report.txt`
> micro avg: precision=0.7326 recall=0.8632 f1=0.7925 support=2069.0
limits: single model (GPT-5 default via GPT_MODEL env), one run, 332 files; no seed or repeat count stated.

### 4. technique: LLM content labelling uses a strict JSON schema whose reasoning field precedes an enum-constrained label list and a 1-10 confidence, with a per-label binary Yes/No instruction and few-shot examples.
file: `scripts/classification/train_gpt.py`
> "reasoning": {
>                 "type": "string",
>                 "description": "Step-by-step analysis of the file. Identify key sections and explain why each chosen label applies."
>             },
>             "output": {
>                 "type": "array",
>                 "items": {"type": "string", "enum": list(LABEL_KEYS)},
file: `scripts/classification/train_gpt.py`
> "description": "Overall confidence score (1-10) for the chosen set of labels."
file: `scripts/classification/train_gpt.py`
> "For each label below, ask the question: \"Does this file contain the <LABEL_DISPLAY_NAME> label?\" "

### 5. finding: Context files are maintained like code: the corpus has 922 CLAUDE.md files with 5655 commit rows, 694 AGENTS.md with 2767, and 687 copilot-instructions with 2237.
file: `datasets/derived/statistics/dataset_summary.csv`
> agents,datasets/original/agents_dataset.csv,datasets/derived/commits/agents_commit_changes.csv,694,694,2767,694,2721
> claude,datasets/original/claude_dataset.csv,datasets/derived/commits/claude_commit_changes.csv,922,922,5655,922,5636
> copilot-instructions,datasets/original/copilot-instructions_dataset.csv,datasets/derived/commits/copilot-instructions_commit_changes.csv,687,687,2237,687,2217
limits: none stated; one repo per file per tool, public GitHub repos only.
