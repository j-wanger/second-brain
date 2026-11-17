---
repo: mehedisresearch__AGIT-Template
url: https://github.com/mehedisresearch/AGIT-Template
commit: ee1790ddc391a5493d08bb21e28896fcc1b6baa4
studied: 2026-11-16
files_read: [README.md, rq1_adoption/summary.md, rq2_taxonomy/summary.md, rq2_consistency/summary.md, rq2_consistency/README.md, rq3_maintenance/summary.md, generation_agit_instruct/README.md, generation_agit_instruct/data/BENCHMARK.md, generation_agit_instruct/results/summary.md, generation_agit_instruct/results/metrics_r1_cosine_4systems.md, generation_agit_instruct/results/compliance_required_vs_gap.md, generation_agit_instruct/results/summary_per_category_4systems.md, generation_agit_instruct/prompts/agit_template_16categories_slim.md, generation_agit_instruct/prompts/rag_user_prompt.md, generation_agit_instruct/scripts/api_prompts.py, rq1_adoption/analysis/METHODOLOGY.md, rq2_taxonomy/analysis/METHODOLOGY.md, rq3_maintenance/analysis/METHODOLOGY.md, rq3_maintenance/README.md, rq3_maintenance/rq3_results.json, rq3_maintenance/analysis/analyze_rq3_maintenance.py, rq3_maintenance/analysis/analyze_rq3_durability_all16.py, rq2_consistency/analysis/README.md, rq2_consistency/analysis/llm_judge_n386_summary.md, rq2_consistency/analysis/rq2_divergent_scope_report.md, rq2_consistency/analysis/scope_report_n386.md, rq2_consistency/analysis/run_batch_judge_n386.py, generation_agit_instruct/archive_data/PAPER_NARRATIVE.md, generation_agit_instruct/archive_data/FILTER_README.md, generation_agit_instruct/prompts/system_prompt.txt, generation_agit_instruct/prompts/zero_shot_user_prompt.md, generation_agit_instruct/prompts/agit_template_16categories.md, generation_agit_instruct/results/summary_required_vs_gap.md, generation_agit_instruct/results/systems/README.md, generation_agit_instruct/results/systems/codellama13b_base_summary.md, generation_agit_instruct/results/systems/codellama13b_qlora_summary.md, generation_agit_instruct/scripts/README.md, generation_agit_instruct/scripts/build_agit_instruct_4fmt.py, generation_agit_instruct/scripts/build_agit_generic_splits.py, generation_agit_instruct/scripts/score_three_tiers_4fmt.py, DATA_MANIFEST.md]
deepened: 2026-11-16
---
Replication package for an empirical study of agent instruction files (AGENTS.md, CLAUDE.md, Copilot instructions, Cursor rules) across 1,000 GitHub repos: adoption, a 16-category content taxonomy, cross-format consistency, maintenance over time, and a benchmark for generating such files with LLMs.

## Items

### 1. finding: 58.2% of 1,000 GitHub repos carried at least one agent instruction file (66.2% of the top 500, 50.2% of the bottom 500); AGENTS.md was most common (50.0% / 31.6%) and multi-format repos were 42.2% / 21.6%.
file: `rq1_adoption/summary.md`
> - Any of 4 formats: **582** (58.2%)
> - bottom: **251/500** (50.2%)
> - top: **331/500** (66.2%)
file: `rq1_adoption/summary.md`
> | bottom | 500 | 50.2 | 31.6 | 24.6 | 17.6 | 2.8 |
> | top | 500 | 66.2 | 50.0 | 40.4 | 23.2 | 4.6 |
>
> Multi-format %: {'bottom': 21.6, 'top': 42.2}
file: `README.md`
> | **RQ1 — Adoption** | **1,000** repos; **582** with ≥1 of 4 formats (**66.2%** top / **50.2%** bottom; overall **58.2%**) | `rq1_adoption/` |
limits: 1,000 repos (500 top, 500 bottom by the authors' ranking); four formats only, SKILL.md and GEMINI.md excluded.

### 2. finding: Across 3,387 instruction files, build/run/install (87.1% of AGENTS.md) and do/don't rules (80.1% to 90.5%) dominate, while ownership/contacts (15.4% to 25.6%) and maintenance/when-to-update (3.1% to 39.7%) are rare.
file: `rq2_taxonomy/summary.md`
> | 3. Build / run / install             |        87.1 |        71.2 |           55.4 |                   70.1 |                4 |
file: `rq2_taxonomy/summary.md`
> | 9. Do / Don't rules                  |        80.1 |        69.8 |           84.6 |                   90.5 |                4 |
file: `rq2_taxonomy/summary.md`
> | 15. Ownership / contacts             |        25.6 |        17.9 |           15.4 |                   16.2 |                4 |
> | 16. Maintenance / when to update     |        36.6 |        39.7 |            3.1 |                   26.8 |                3 |
file: `README.md`
> | **RQ2 — Content** | **3,387** files labeled with **16** categories (4 formats); instruction consistency **n=150** / **n=386** (population **3154**) | `rq2_taxonomy/`, `rq2_consistency/` |
limits: manual coding with a 16-category taxonomy; 1677 AGENTS.md, 1107 CLAUDE.md, 538 Copilot, 65 Cursor files; inter-rater agreement for the taxonomy not stated in the summary.

### 3. finding: When a repo keeps several agent instruction formats, matched sections were Equivalent 32.6%, Complementary 51.3%, Divergent 16.1% and Contradictory 0% (n=386); auto labels agreed with manual ones only 60.4% (Cohen κ 0.452).
file: `rq2_consistency/summary.md`
> | Equivalent | 48 | 32.0% | 126 | 32.6% |
> | Complementary | 79 | 52.7% | 198 | 51.3% |
> | Divergent | 23 | 15.3% | 62 | 16.1% |
> | Contradictory | 0 | 0.0% | 0 | 0.0% |
file: `rq2_consistency/summary.md`
> | Agreement | 88/150 (58.7%) | 233/386 (60.4%) |
> | Cohen κ | 0.430 | 0.452 |
limits: n=150 and a similarity-stratified n=386 sample from a 3154-pair population (seed 42); κ is manual vs automatic labels, not between two human coders.

### 4. finding: Agent instruction files are often written once and left: 34.4% to 47.7% of files per format were touched only once in agentic PRs; deleted headings were rarer for security (survive rate 0.866) than for tooling-specific agent config (0.720).
file: `rq3_maintenance/summary.md`
> - AGENTS.md: n=157, med_touches=2.0, med_churn=0.0, abandoned=38.2%
> - CLAUDE.md: n=122, med_touches=2.0, med_churn=0.014, abandoned=34.4%
> - Cursor rules: n=20, med_touches=2.0, med_churn=0.399, abandoned=40.0%
> - Copilot instructions: n=149, med_touches=2.0, med_churn=0.0, abandoned=47.7%
file: `rq3_maintenance/summary.md`
> Notes: {'source': 'AIDev-pop pr_commit_details filtered to instruction paths', 'timestamps': 'PR merged_at (fallback created_at)', 'trigger_coding': 'Automated heuristic; dual-coder κ pending', 'abandoned_def': 'Exactly one touch in AIDev-pop window'}
file: `rq3_maintenance/summary.md`
>     Tooling-specific agent config           383           149          532         0.720
file: `rq3_maintenance/summary.md`
>                Security / secrets           116            18          134         0.866
limits: 448 files in 283 repos from the AIDev-pop PR dataset window; "abandoned" means exactly one touch in that window; trigger coding is an automated heuristic with dual-coder κ pending.

### 5. finding: Generating an instruction file with 3 retrieved examples from other repos beat zero-shot for gpt-4o-mini (ROUGE-1 F 0.4585 vs 0.4225, n=62) but lowered template compliance (0.6919 vs 0.7387); CodeLlama-13B QLoRA scored lower than base on full-file ROUGE-1 (0.2727 vs 0.3044).
file: `generation_agit_instruct/results/metrics_r1_cosine_4systems.md`
> | gpt-4o-mini zero_shot | 0.4225 | 0.6806 | 62 |
> | gpt-4o-mini RAG | 0.4585 | 0.6830 | 62 |
> | CodeLlama-13B base | 0.3044 | 0.3731 | 62 |
> | CodeLlama-13B QLoRA | 0.2727 | 0.6075 | 62 |
file: `generation_agit_instruct/results/compliance_required_vs_gap.md`
> | zero_shot | 0.7387 | 7.39 | 0.7903 | 3.95 | 0.0000 |
> | rag | 0.6919 | 6.92 | 0.7516 | 3.76 | 0.0000 |
file: `generation_agit_instruct/prompts/rag_user_prompt.md`
> - `top_k=3`, exclude same repo as the query
limits: 62 test files from 52 repos; lexical and embedding similarity to the human-written file, not downstream agent performance; single generation per file; test set filtered from 77 by dropping SKILL/GEMINI files without re-generation.

### 6. finding: A regex probe in the eval scored the Ownership category as present in 0% of generations; fixing the probe (`\bowner\b` does not match "ownership") raised gpt-4o-mini zero-shot presence to 1.0000.
file: `generation_agit_instruct/results/summary_per_category_4systems.md`
> Legacy probes missed the literal heading `Ownership / contacts` (`\bowner\b` does not match `ownership`; `\bcontact\b` does not match `contacts`). Maintenance used `\bmaintain`, which incorrectly claimed `Maintainers`.
file: `generation_agit_instruct/results/summary_per_category_4systems.md`
> | gpt-4o-mini zero_shot | 0.0000 | 1.0000 | +1.0000 | 0 | 62 |
limits: n=62 generations; the content metrics in the R1/cosine table still use the legacy probes, per its own note.

### 7. technique: When few-shot examples exceed a per-example budget (8,000 chars), keep every `##` heading and trim lines from the longest section bodies instead of cutting the file from the end, so later sections stay visible.
file: `generation_agit_instruct/scripts/api_prompts.py`
>     Preserves **all** ``##`` section headings. Prefers full section bodies
>     (generic-intent outputs are usually short bullets). When ``max_chars`` is
>     exceeded, distributes the budget across sections — keep every heading,
>     trim bullet lines per section — instead of truncating the whole file from
>     the start (which hid later sections).
file: `generation_agit_instruct/prompts/rag_user_prompt.md`
> - Few-shot bodies use section-aware truncation (preserve all `##` headings; default 8,000 chars per example)
file: `generation_agit_instruct/scripts/api_prompts.py`
>     # Shrink longest bodies (drop trailing lines/bullets) until under budget.

### 8. finding: A gpt-4o judge agreed with the offline similarity-based consistency labels 91% of the time on high-similarity section pairs (≥0.85) but 33% on low-similarity ones (<0.5); the heuristic labeled 5.4% Contradictory where the LLM labeled none, and re-judging gave the same label on 143/150 (95.3%).
file: `rq2_consistency/analysis/llm_judge_n386_summary.md`
> | high_>=0.85 | 130 | 91% | 119 | 7 | 4 | 0 |
> | low_<0.5 | 128 | 33% | 0 | 81 | 47 | 0 |
file: `rq2_consistency/analysis/llm_judge_n386_summary.md`
> | Contradictory | 21 | 5.4% |
file: `rq2_consistency/analysis/llm_judge_n386_summary.md`
> Re-judged labels match prior n=150 run on **143/150** (95.3%) pairs.
file: `rq2_consistency/analysis/llm_judge_n386_summary.md`
> - Seed **42**; texts truncated to **800** chars (same as n=150 judge)
limits: n=386 similarity-stratified pairs (128/128/130 per bin), gpt-4o via Batch, section texts truncated to 800 chars; agreement is LLM vs heuristic, no human gold; stability from one re-judge of the n=150 subset.

### 9. finding: Most "Divergent" instruction pairs across formats in one repo are scope differences, not conflicts: 50 of 62 LLM-Divergent (80.6%) and 117 of 160 auto-Divergent (73.1%) pairs compare files for different directories or components, often a root file vs a SKILL.md.
file: `rq2_consistency/analysis/scope_report_n386.md`
> **50 of 62 LLM-Divergent pairs** and **117 of 160 auto-Divergent pairs** are explained by different directory/component scope under the same conservative A/B/C scheme as the n=150 audit.
file: `rq2_consistency/analysis/scope_report_n386.md`
> | **LLM label = Divergent** | **62** | **50 (80.6%)** | **11 (17.7%)** | **1 (1.6%)** |
> | **Auto label = Divergent** | **160** | **117 (73.1%)** | **41 (25.6%)** | **2 (1.2%)** |
file: `rq2_consistency/analysis/scope_report_n386.md`
> - Pairing is **same-repo, cross-format, same-category**; paths are **not** constrained to the same directory/component.
limits: conservative manual A/B/C coding (coder count not stated); n=386 sample, n=150 audit gave 42/64 (65.6%); the pairing design does not control path scope, which the authors note produces the effect.

### 10. finding: The metric's scope flips the ranking of instruction-file generators: QLoRA CodeLlama-13B had the highest full-file ROUGE-1 precision (0.5969) but recall 0.2104, so gpt-4o-mini RAG wins full-file ROUGE-L F (0.1755) while QLoRA wins on overlapping sections only (0.2050).
file: `generation_agit_instruct/results/systems/codellama13b_qlora_summary.md`
> | codellama13b_qlora | 0.5969 | 0.2104 | 0.2649 | 0.0666 | 0.3280 | 0.1070 | 0.1348 | 0.2404 |
file: `generation_agit_instruct/results/systems/codellama13b_qlora_summary.md`
> - Full-file ROUGE-L F: **gpt-4o-mini_rag** (0.1755)
> - Overlap ROUGE-L F: **codellama13b_qlora** (0.2050)
file: `generation_agit_instruct/results/systems/codellama13b_qlora_summary.md`
> - Train / val / test: **2066** / **262** / **77**
limits: n=77 test files (66 scored on overlap for QLoRA), single generation each, lexical similarity to the human file rather than agent outcomes; the mixed-format split predates the four-format benchmark.

### 11. finding: Edits to agent instruction files in agentic PRs were classified 24.3% reactive (fixes, review feedback), 34.6% proactive and 37.0% proactive with co-changed code; AGENTS.md edits were 16.5% reactive.
file: `rq3_maintenance/rq3_results.json`
>     "reactive_pct_overall": 24.3,
>     "proactive_pct_overall": 34.6,
>     "proactive_cochange_pct_overall": 37.0,
file: `rq3_maintenance/rq3_results.json`
>       "proactive": 52.5,
>       "proactive_cochange": 28.0,
>       "reactive": 16.5,
file: `rq3_maintenance/analysis/analyze_rq3_maintenance.py`
> REACTIVE_MSG=re.compile(r'\b(fix|bug|fail|broken|regress|ci|lint|error|review|feedback|address|hotfix|revert|typo)\b',re.I)
limits: 2,146 touches of 448 files in the AIDev-pop window; triggers from a keyword-and-task-type heuristic, with dual-coder κ pending.

### 12. instance: To benchmark generating instruction files without memorised specifics, gold sections are rewritten into generic intents (repo commands, paths and stack removed) and splits hold out whole repositories (unmeasured).
file: `generation_agit_instruct/archive_data/PAPER_NARRATIVE.md`
> For each retained file we convert gold sections into **generic intents** under the same **16 taxonomy categories**, stripping repository-specific commands, paths, and stack details while preserving instructional meaning.
file: `generation_agit_instruct/archive_data/PAPER_NARRATIVE.md`
> We then form train/validation/test splits with **repository-level holdout** (no repository appears in more than one split).
