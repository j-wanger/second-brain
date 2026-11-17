---
repo: SAILResearch__mcp-tool-description-augmentation
url: https://github.com/SAILResearch/mcp-tool-description-augmentation
commit: 63707d7bbcc5d9e742cf61655c6dce40b9fc4c96
studied: 2026-11-16
files_read: [README.md, docs/technical-blog.md, mcpuniverse/scripts/description_evaluation_prompt.py, mcpuniverse/scripts/optimize_tool_descriptions.py, mcpuniverse/scripts/utils/discover_examples_limitations.py, mcpuniverse/scripts/utils/generate_synthetic_tasks.py, mcpuniverse/utils/tool_descriptions.py, mcpuniverse/utils/task_search.py, mcpuniverse/agent/base.py, mcpuniverse/llm/truncation.py, mcpuniverse/llm/base.py, scripts/wilcoxon_grounding_component_scores.py, scripts/wilcoxon_deepeval_component_grounding.py, scripts/task_wise_evaluator-FR-vs-Without-Example_mcnemar_results.csv, scripts/task_wise_evaluator-FR-vs-Best-Combo_mcnemar_results.csv, scripts/confusion_matrix_data_chi2_results.csv, scripts/task_wise_evaluator-FR-vs-BC-vs-Without-Example_cochran_results.csv, analysis_output/wilcoxon_grounding_vs_non_grounding_results.csv, analysis_output/wilcoxon_mcp_universe_bo_ao_results_after_grounded.csv, analysis_output/wilcoxon_deepeval_component_grounding_results_updated.csv, tool-quality-score-by-server-all-components.csv, scripts/rater-agreement.csv]
---
Replication package (a fork of Salesforce MCP-Universe) for a study on MCP tool-description quality: an LLM rubric that grades descriptions on six components, an LLM pipeline that rewrites ("augments") them, optionally grounded in the tool's source code or in observed executions, and benchmark ablations of which description components affect agent success.

## Items

### 1. technique: LLM judge grades each tool description on six 1-5 components (purpose, usage guideline, limitation, parameter explanation, examples balance, length); overall = ((sum - 6) / 24) * 100; "Bad" if any component scores below 3
file: `mcpuniverse/scripts/description_evaluation_prompt.py`
> Judge Tool Description Quality Using 6-Component Rubric
file: `mcpuniverse/scripts/description_evaluation_prompt.py`
> Step 1: Score each of the 6 components on 1-5 scale
> Step 2: Sum all 6 scores (range: 6-30)
> Step 3: Convert to 0-100 scale using:
>    overall_quality_score = ((sum_of_scores - 6) / 24) * 100
file: `mcpuniverse/scripts/description_evaluation_prompt.py`
> A description is Bad if:
> - Any of the six rubric dimensions score below 3, or
> - Examples replace the description instead of supporting it.

### 2. idea: Tool descriptions should explain purpose, when (and when not) to use the tool, what each parameter does, and what the tool does not return, with prose prioritised over examples
file: `mcpuniverse/scripts/optimize_tool_descriptions.py`
>     - Explain every detail about the tool,including what it does , e.g., Purpose 
>     - when it should be used (and when it should not), e.g., usage guideline, 
>     - what each parameter means, how the parameters affect behaviour,e.g., parameter explanation, 
>     - and any important caveats or limitations such as information the tool does not return, e.g., limitation. 
>     Offer  enough context for the LLM to decide when and how to call the tool effectively. Prioritise descriptions over examples. 

### 3. technique: Ground description rewriting in the tool's own source code: the extracted implementation is pasted into the optimizer prompt with an instruction to prefer conservative wording and not invent details
file: `mcpuniverse/scripts/optimize_tool_descriptions.py`
>             "Use this source code to ground factual claims about behavior, parameters, "
>             "return values, side effects, and limitations when it is relevant. If the "
>             "code is incomplete or ambiguous, prefer conservative wording and do not "
>             "invent details."
file: `README.md`
> Use `scripts/mcp_tool_source_parser_v3.py` to extract implementation code for
> each MCP tool before running grounded description evaluation. The parser joins
> tool metadata with a repository map, clones missing GitHub repositories into a
> local cache, detects Python, JavaScript/TypeScript, or Go MCP implementations,

### 4. technique: Derive a tool's examples and limitations from execution: generate hard-first synthetic tasks per tool, run them with a ReAct agent, then an LLM writes Examples/Limitations where every bullet must be backed by an observed call
file: `mcpuniverse/scripts/utils/discover_examples_limitations.py`
>   2. Runs every task through a ReAct agent wired to that server.
>   3. Collects per-tool execution traces (tool name, arguments, response, errors).
>   4. Sends the aggregated trace evidence to an OpenAI LLM to synthesise an
>      ``additional_description`` block containing concrete examples and limitations.
file: `mcpuniverse/scripts/utils/discover_examples_limitations.py`
>   Every bullet must be backed by something actually seen in the observations.
>   Do NOT copy generic API-design advice; only include tool-specific findings.
file: `README.md`
> Hard and very hard tasks deliberately target edge cases, boundary values,
> unusual inputs, brittle parameter combinations, or tool-specific failure
> boundaries.

### 5. technique: Tool reliability in the description: a recency-weighted success rate (weight 0.8 per day of age, last 50 runs) is appended as "TOOL PERFORMANCE SCORE"; tools whose failure rate exceeds 0.5 can be filtered out
file: `mcpuniverse/utils/task_search.py`
>     records_to_check: int = 50,
>     decay: float = 0.8,
file: `mcpuniverse/utils/task_search.py`
>         age_days = (now - created_at).total_seconds() / (60 * 60 * 24)
>         weight = decay ** max(age_days, 0)
>         denominator += weight
>         if record.is_success:
>             numerator += weight
file: `mcpuniverse/utils/task_search.py`
>     failure_threshold: float = 0.5,
file: `mcpuniverse/utils/tool_descriptions.py`
>         sections.append(f"TOOL PERFORMANCE SCORE: {score}")
>         sections.append(
>             "Tools with higher performance scores may perform better and can be preferred when appropriate."
>         )

### 6. technique: Tool responses over MAX_TOKEN_LEN tokens (example 16000) are truncated structure-aware: JSON dicts/lists drop leading entries until they fit, plain text keeps the tail behind a "..." prefix
file: `README.md`
> | `MAX_TOKEN_LEN` | Maximum number of tokens from a tool response to keep before invoking the LLM | `16000` |
file: `mcpuniverse/llm/truncation.py`
>     def _truncate_list(self, value: List[Any]) -> List[Any]:
>         items = [self._truncate_structure(item) for item in value]
>         working = list(items)
>         while working:
>             if self.count_tokens(json.dumps(working, ensure_ascii=False)) <= self.max_tokens:
>                 return working
>             working.pop(0)
>         return []
file: `mcpuniverse/llm/truncation.py`
>         keep_tokens = tokens[-available:]
>         truncated_body = self._decode(keep_tokens)
>         if not truncated_body:
>             return ""
>         if use_prefix:
>             return f"...{truncated_body}"

### 7. finding: Original MCP-Universe tool descriptions score low on the rubric (medians 1.0-2.0 per component) and grounded augmentation raises every median to 4.7-5.0 across 197 paired tools (Wilcoxon, every p-value far below the 5 percent level)
file: `analysis_output/wilcoxon_mcp_universe_bo_ao_results_after_grounded.csv`
> component,n_pairs,statistic,p_value,median_bo,median_ao,median_diff,rank_biserial_effect
> purpose,197,0.0,3.270285164963077e-34,2.0,5.0,2.7,1.0
> usage_guideline,197,0.0,2.9908446017447897e-35,1.0,5.0,4.0,1.0
> limitation,197,0.0,1.5461814591476994e-34,1.0,5.0,3.7,1.0
> parameter_explanation,197,11.0,6.182774380546447e-34,2.0,4.7,2.7,0.9988604578887392
> examples,197,0.0,6.349917373465823e-35,1.0,5.0,3.7,1.0
> length,197,0.0,1.5678669820406437e-34,1.3,5.0,3.7,1.0
limits: rubric scores come from LLM judges grading against the same rubric the optimizer was prompted with, so the gain partly measures rubric compliance, not agent benefit; n=197 tool pairs; judge models per README are gpt-41-mini, haiku-35 and qwen3-32b averaged; no agent-outcome measure in this table.

### 8. finding: Removing examples from augmented descriptions made no significant difference to task success in any of 5 domains (McNemar, e.g. web_search GLM-4.5: 9 vs 4 discordant wins, p=0.2672574931543847)
file: `scripts/task_wise_evaluator-FR-vs-Without-Example_mcnemar_results.csv`
> domain,Model,FR_only_wins,WEx_only_wins,p_value,Impact_Significant,Conclusion
> 3d_design,Qwen3-Coder,1,1,1.0,False,No Significant Impact (Examples Redundant)
> financial_analysis,GPT-4.1,5,4,1.0,False,No Significant Impact (Examples Redundant)
> location_navigation,GPT-4.1,5,3,0.7236736098317629,False,No Significant Impact (Examples Redundant)
> repository_management,Qwen3-Coder,0,1,1.0,False,No Significant Impact (Examples Redundant)
> web_search,GLM-4.5,9,4,0.2672574931543847,False,No Significant Impact (Examples Redundant)
file: `scripts/task_wise_evaluator-FR-vs-BC-vs-Without-Example_cochran_results.csv`
> "('financial_analysis',)",0.24659696394160646,False,,,,False,No significant difference among 3 methods
limits: one model per domain; per-domain task counts are small (discordant pairs 1 to 13); a non-significant result is not evidence of equivalence; the "Examples Redundant" label is the authors' interpretation.

### 9. finding: Full augmented descriptions vs the best component subset: no significant success difference by McNemar (e.g. financial_analysis GPT-4.1: 23 vs 27 successes, p=0.2890625), yet a chi-squared file on the same tables flags BC_more_than_FR (e.g. 3d_design p=0.001762661785974913)
file: `scripts/task_wise_evaluator-FR-vs-Best-Combo_mcnemar_results.csv`
> domain,Model,FR_total_success,BC_total_success,FR_only_wins (b),BC_only_wins (c),Both_pass (a),Both_fail (d),p_value,phi_signed,BC_statistically_better
file: `scripts/task_wise_evaluator-FR-vs-Best-Combo_mcnemar_results.csv`
> financial_analysis,GPT-4.1,23,27,2,6,21,11,0.2890625,0.5911561035156879,False
file: `scripts/confusion_matrix_data_chi2_results.csv`
> domain,Model,FR_success,BC_success,FR_only,BC_only,Both,None,chi2,p_value,phi_signed,BC_more_than_FR
> 3d_design,Qwen3-Coder,4,5,0,1,4,14,9.781607142857144,0.001762661785974913,3.1275560974756544,True
limits: one model per domain, 19 to 55 tasks per domain; the chi-squared test on a paired 2x2 tests association between conditions, not a difference, so the McNemar result is the relevant one; "best combo" was chosen post hoc.

### 10. finding: Rewriting descriptions in a second version cut Parameter_Explanation hallucination (mean 0.7474226804123711 to 0.20618556701030927, n=194) and raised faithfulness (0.6678332263383809 to 0.9101693838807241), by DeepEval
file: `analysis_output/wilcoxon_deepeval_component_grounding_results_updated.csv`
> Parameter_Explanation,faithfulness_score,194,1104.0,4.49623835467233e-18,0.8101135190918473,0.7142857142857143,1.0,0.2857142857142857,0.19999999999999996,0.6678332263383809,0.9101693838807241,0.24233615754234308,129,23,42
> Parameter_Explanation,hallucination_score,194,558.0,2.8653573632686e-21,-0.8536585365853658,1.0,0.0,-1.0,-1.0,0.7474226804123711,0.20618556701030927,-0.5412371134020618,9,114,71
file: `scripts/wilcoxon_deepeval_component_grounding.py`
> The script compares two DeepEval detail CSVs, usually version 1 and version 2,
limits: the results file does not itself say what changed between version 1 and version 2 (README links versioning to source-code grounding); DeepEval faithfulness/hallucination are LLM-judged; Examples component had only 45 pairs and showed no significant change.

### 11. finding: Grading with vs without source-code grounding only shifted parameter_explanation materially (mean 1.401507537688442 to 1.9819095477386934, 146 of 199 tools improved, Holm p 7.468511847973912e-17); purpose fell slightly
file: `analysis_output/wilcoxon_grounding_vs_non_grounding_results.csv`
> purpose_score,199,1908.0,0.9998778422795155,-3.6681462360976824,0.2600279923991717,-0.3969658659924147,2.0,2.0,0.0,2.4693467336683415,2.3412060301507536,-0.12814070351758794,36,76,87,1.0
file: `analysis_output/wilcoxon_grounding_vs_non_grounding_results.csv`
> parameter_explanation_score,199,12265.5,1.2447519746623187e-17,8.468323363519888,0.6003035270332222,0.7487168520102652,1.0,2.0,1.0,1.401507537688442,1.9819095477386934,0.5804020100502513,146,21,32,7.468511847973912e-17
limits: n=199 paired tools; the script's default alternative is one-sided 'with-greater' (grounded scores higher), so purpose's p near 1 reflects a decrease, not a tested decline; LLM-judged rubric scores; the file does not state the judge model.
