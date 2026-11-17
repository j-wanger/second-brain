---
repo: ace-agent__ace
url: https://github.com/ace-agent/ace
commit: 82709de050e1db6e6ef2f07bcb0393560b94992a
studied: 2026-11-16
files_read: [README.md, EXTENDING_ACE.md, ace/ace.py, ace/ace_batch.py, ace/core/curator.py, ace/core/reflector.py, ace/core/bulletpoint_analyzer.py, ace/prompts/generator.py, ace/prompts/reflector.py, ace/prompts/curator.py, playbook_utils.py]
---
Reference implementation of Agentic Context Engineering (ACE): an LLM improves on a task by evolving a sectioned "playbook" of bullet-point strategies in its prompt, through a Generator / Reflector / Curator loop, instead of by fine-tuning.

## Items

### 1. idea: Update agent context with incremental, localized delta edits rather than full rewrites, because iterative rewriting erodes accumulated detail ("context collapse") and favors brevity
file: `README.md`
> ACE introduces structured, incremental updates guided by a grow-and-refine principle, preserving detailed, domain-specific knowledge while remaining comprehensive and scalable throughout adaptation.
file: `README.md`
> This design prevents the **context collapse** problem where iterative rewriting erodes details over time.

### 2. technique: Context is a list of ID-tagged bullets with helpful/harmful counters; the generator returns the bullet IDs it used, only those go to the reflector, which tags each helpful/harmful/neutral and the counts are incremented
file: `ace/prompts/generator.py`
> - bullet_ids: each line in the playbook has a bullet_id. all bulletpoints in the playbook that's relevant, helpful for you to answer this question, you should include their bullet_id in this list
file: `ace/prompts/reflector.py`
> - You need to analyze these bulletpoints, and give the tag for each bulletpoint, tag can be ['helpful', 'harmful', 'neutral'] (for the generator to generate the correct answer)
file: `playbook_utils.py`
>             if tag == 'helpful':
>                 parsed['helpful'] += 1
>             elif tag == 'harmful':
>                 parsed['harmful'] += 1
>             # neutral: no change

### 3. technique: Curator LLM emits only a JSON list of ADD operations (section + content); code assigns IDs and appends; UPDATE/MERGE/DELETE are unimplemented TODOs, contrary to the README's "de-duplication and pruning"
file: `ace/prompts/curator.py`
> - Do NOT regenerate the entire playbook - only provide the additions needed
file: `playbook_utils.py`
>     TODO: Future Operations (not implemented yet)
>     - UPDATE: Rewrite existing bullets to be more accurate or comprehensive
>     - MERGE: Combine related bullets into stronger ones  
>     - CREATE_META: Add high-level strategy sections
>     - DELETE: Remove outdated or incorrect bullets (if needed)
file: `ace/core/curator.py`
>         """ACE currently applies only ADD operations; ignore unsupported proposal types."""
file: `README.md`
> 3. **Curator** converts lessons into structured delta updates with helpful/harmful counters, using deterministic merging with de-duplication and pruning

### 4. technique: Optional (default off) dedup pass embeds bullets with all-mpnet-base-v2, groups pairs at cosine >= 0.90, and has an LLM merge each group into the first ID with summed counters
file: `ace/core/bulletpoint_analyzer.py`
>         embedding_model_name: str = 'all-mpnet-base-v2'
file: `ace/core/bulletpoint_analyzer.py`
>                 if similarity_matrix[i, j] >= threshold:
file: `ace/core/bulletpoint_analyzer.py`
> 1. Keep the ID from the first entry: [{base_id}]
> 2. Use combined counts: helpful={total_helpful} harmful={total_harmful}
file: `ace/ace.py`
>             'bulletpoint_analyzer_threshold': config.get('bulletpoint_analyzer_threshold', 0.90)
file: `README.md`
> | `--use_bulletpoint_analyzer` | Enable bulletpoint analyzer for playbook deduplication and merging | False |

### 5. technique: On a wrong answer, up to max_num_rounds (default 3) reflect-then-regenerate rounds stop at the first correct answer; correct answers are still reflected on to credit helpful bullets; curator runs every curator_frequency steps
file: `ace/ace.py`
>             'max_num_rounds': config.get('max_num_rounds', 3),
file: `ace/ace.py`
>                 if data_processor.answer_is_correct(final_answer, target):
>                     print(f"Corrected after reflection round {round_num + 1}!")
>                     is_correct = True
>                     break
file: `ace/ace.py`
>             # For correct answers - still run reflector to tag helpful bullets
file: `ace/ace.py`
>         if step % curator_frequency == 0:

### 6. technique: Batched mode splits reflections into floor(sqrt(n)) groups, runs curator proposals in parallel against one playbook snapshot, then a reducer LLM dedups them and the result is applied once, so order cannot matter
file: `ace/ace_batch.py`
>                 num_groups = max(1, int(original_reflection_count ** 0.5))
file: `ace/ace_batch.py`
>         # All curator proposal calls below read from the same base playbook. Only the
>         # reducer output is applied, so chunk order cannot affect playbook updates.
file: `ace/prompts/curator.py`
> - Synthesize overlapping proposals into a single more specific ADD operation.
> - Drop proposals that are already covered by the current playbook.
> - Drop vague, redundant, or low-value proposals.
file: `ace/ace_batch.py`
>         # API-error samples get score 0 and are excluded from playbook updates.

### 7. instance: The playbook "token budget" (default 80000) is only text in the curator prompt; no code measures or enforces it, so growth is bounded only by the curator's judgment (unmeasured)
file: `ace/prompts/curator.py`
> - Total token budget: {token_budget} tokens
file: `ace/ace.py`
>             'token_budget': config.get('playbook_token_budget', 80000),

### 8. instance: Learned context is model-selected like weights: offline mode keeps the playbook with best validation accuracy, online mode tests each window before training on it (unmeasured)
file: `ace/ace.py`
>                         if acc > best_accuracy:
>                             best_accuracy = acc
>                             self.best_playbook = self.playbook
file: `ace/ace.py`
>             # STEP 1: TEST on window with current playbook (before training)

### 9. finding: ACE reports +10.6% on AppWorld agent tasks and +8.6% on FiNER + XBRL Formula; offline -82.3% latency and -75.1% rollouts vs GEPA; online -91.5% latency and -83.6% token cost vs Dynamic Cheatsheet
file: `README.md`
> ACE consistently outperforms strong baselines, achieving average gains of **+10.6%** on agent tasks and **+8.6%** on domain-specific benchmarks, across both offline and online adaptation settings.
file: `README.md`
> - **Offline (AppWorld)**: -82.3% latency and -75.1% rollouts vs GEPA
> - **Online (FiNER)**: -91.5% latency and -83.6% token cost vs Dynamic Cheatsheet
file: `README.md`
> | **Agent Tasks** | AppWorld | +10.6% | Matches top-ranked production-level agent (GPT-4.1) on average and surpasses it on harder test-challenge split, using smaller open-source model |
limits: none stated in the repo; numbers are summarized from the arXiv paper (2510.04618) without trial counts or model versions; the repo ships no AppWorld harness (only finance, mind2web, mind2web2 evals), and the shipped curator applies only ADD operations, so it may differ from the evaluated system.
