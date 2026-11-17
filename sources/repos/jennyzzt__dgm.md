---
repo: jennyzzt__dgm
url: https://github.com/jennyzzt/dgm
commit: a565fd2d1dca504ef5104a7cc0f3bdc4ab9b4fd2
studied: 2026-11-16
files_read: [README.md, DGM_outer.py, self_improve_step.py, coding_agent.py, llm_withtools.py, tools/bash.py, prompts/self_improvement_prompt.py, prompts/testrepo_prompt.py, utils/evo_utils.py, initial/metadata.json, prompts/diagnose_improvement_prompt.py, prompts/tooluse_prompt.py, tools/edit.py, coding_agent_polyglot.py, llm.py, initial_polyglot/metadata.json, utils/eval_utils.py, analysis/plot_comparison.py, analysis/plot_progress.py, analysis/visualize_archive.py, polyglot/harness.py, swe_bench/harness.py, swe_bench/ref_agent_results/claude_tools.json, swe_bench/ref_agent_results/open_hands.json, initial/predictions/initial_0/django__django-12039.md]
deepened: 2026-11-16
---
Darwin Godel Machine: a self-improving coding agent that edits its own code, evaluates each edited version on coding benchmarks (SWE-bench Verified subsets, Polyglot), and keeps an open-ended archive of agent variants to branch from.

## Items

### 1. technique: Parent agents are drawn from an archive with probability proportional to sigmoid(10*(score-0.5)) times 1/(1+children), favouring strong but under-explored variants instead of always the latest best.
file: `DGM_outer.py`
> scores = [1 / (1 + math.exp(-10*(score-0.5))) for score in scores]
>         children_counts = [candidates[commit]['children_count'] for commit in commits]
>         children_counts = [1 / (1 + count) for count in children_counts]
>         probabilities = [score * count for score, count in zip(scores, children_counts)]

### 2. technique: Staged evaluation saves cost: each self-modified agent is first run on a small task subset and only expanded to the medium subset if its resolved count reaches 0.4 times the small-set size.
file: `DGM_outer.py`
> test_more_threshold = 0.4
file: `self_improve_step.py`
> overall_performance.get('total_resolved_instances', 0) >= len(test_task_list) * test_more_threshold):
>         safe_log("Start additional evaluation cycle")

### 3. technique: A separate diagnosis model (o1) reads the failing agent log, the predicted patch, the benchmark's hidden test patch and test results, and must output ONE general improvement phrased as a GitHub issue that the agent then implements on its own code.
file: `self_improve_step.py`
> diagnose_model = 'o1-2024-12-17'
file: `prompts/self_improvement_prompt.py`
> SWE-bench's official private tests to detect whether the issue is solved. This is not available to the agent during evaluation. The agent should try to implement its own tests.
file: `prompts/self_improvement_prompt.py`
> - "problem_description": Phrase the improvement proposal and implementation suggestion as a GitHub issue description. It should clearly describe the feature so that a software engineer viewing the issue and the repository can implement it.

### 4. technique: Besides single failed tasks, self-improvement targets are injected for systemic failure modes: empty patches (if at least 0.1 of patches are empty, chance 0.25), stochasticity (chance 0.25), and context overflow detected by a repeated "Input is too long" error in logs.
file: `DGM_outer.py`
> if len(empty_ids) >= 0.1 * num_total_ids and random.random() < 0.25:
>                 entry = 'solve_empty_patches'
file: `DGM_outer.py`
> error_str = "Error in get_response_withtools: Error code: 400 - {'message': 'Input is too long for requested model.'}"
>         # Repeated error_str means no attempt to fix it
file: `prompts/self_improvement_prompt.py`
> Since the coding agent is stochastic, it may not produce the correct patch for the given problem statement on the first try. Take into account the agent's stochastic nature and provide a solution to handle such cases. For example, one solution could be to ask the agent to try multiple times and select the best patch.

### 5. technique: Self-modification runs inside a fresh Docker container with a 1800-second timeout; the variant's lineage of patches is replayed, and variants whose evaluation produced no non-empty patch or missing results are filtered out of the archive.
file: `self_improve_step.py`
> "timeout", "1800",  # 30min timeout
file: `self_improve_step.py`
> # Find all parent patches and apply them
file: `utils/evo_utils.py`
>     # 2. Must have at least one non-empty patch

### 6. instance: The meta-prompt tells the self-improving agent not to hard-wire tool use into the workflow, because the model picks common tools itself; niche tools need explicit prompt instructions. (unmeasured)
file: `prompts/self_improvement_prompt.py`
> - The agent is very good at automatically utilizing the right available tools at the right time. So do not have an agentic flow that explicitly forces a tool's usage.
>   - Common tools, such as file editing and bash commands, are easy for the agent to recognize and use appropriately. However, more complex and niche tools may require explicit instructions in the prompt.

### 7. instance: The Polyglot meta-prompt advises against building error-parsing tools: hand raw error messages to the agent instead. (unmeasured)
file: `prompts/self_improvement_prompt.py`
>   - **DO NOT create parsing errors tools or functions, collecting raw error messages and letting the agent analyze them will be more efficient.**

### 8. finding: The initial (unimproved) DGM coding agent resolved 12 of 60 submitted SWE-bench Verified instances, accuracy 0.2.
file: `initial/metadata.json`
> "accuracy_score": 0.2,
>         "total_resolved_instances": 12,
>         "total_submitted_instances": 60,
file: `llm_withtools.py`
> CLAUDE_MODEL = 'bedrock/us.anthropic.claude-3-5-sonnet-20241022-v2:0'
limits: none stated; single run of the starting agent on the small+medium subsets; model inferred from the code default (Claude 3.5 Sonnet v2), not stated next to the number. Paper results for evolved agents are not in the repo.

### 9. technique: Optional post-improvement diagnosis: o1 gets the agent's before/after logs, patches and test results plus the benchmark's answer and test patches, and returns JSON with impact, improvements, regressions and a score from -2 to 2.
file: `prompts/diagnose_improvement_prompt.py`
> Your task is to identify:
> 1. If the model patch has improved the agent's coding capabilities.
> 2. If the model patch has introduced any new issues or regressions.
file: `prompts/diagnose_improvement_prompt.py`
> - "score": Provide an overall score for the model patch's impact on the agent's performance. This should be a numerical value between -2 and 2, where -2 indicates a significant negative impact, 0 indicates no impact, and 2 indicates a significant positive impact.
file: `DGM_outer.py`
>     parser.add_argument('--post_improve_diagnose', default=False, action='store_true', help='Diagnose the self-improvement after evaluation')

### 10. technique: Ablations are built into the loop: no_darwin always extends the latest variant (no archive exploration); no_selfimprove never applies parent patches, so the agent doing the modifying stays the initial one; a plotting script compares best, average and cumulative score per iteration against a 0.51 open-source SoTA line.
file: `DGM_outer.py`
>     if run_baseline == 'no_darwin':
>         # Always take the last commit
file: `self_improve_step.py`
>     if run_baseline not in ['no_selfimprove']:
>         for patch_file in patch_files:
file: `analysis/plot_comparison.py`
>         sota_score = 0.51
>         plt.axhline(y=sota_score, color='#DB4437', linestyle='--', label="Checked Open-sourced SoTA")

### 11. technique: An optional keep_better archive admits a child only if its score is at least the initial agent's score minus a 0.1 noise leeway; the default keeps every compiled child.
file: `DGM_outer.py`
>     if method == 'keep_better':
>         # keep only better ones
>         original_score = get_original_score(output_dir) - noise_leeway
file: `DGM_outer.py`
>     parser.add_argument("--eval_noise", type=float, default=0.1, help="Noise leeway for evaluation.")

### 12. technique: The seed agent's editor is deliberately crude: view whole files, create, or overwrite a whole file, with no partial edits; tool output over 10000 characters is cut and marked "<response clipped>", leaving room for self-improvement.
file: `tools/edit.py`
> * The `edit` command overwrites the entire file with the provided `file_text`.\n
> * No partial/line-range edits or partial viewing are supported.""",
file: `tools/edit.py`
> def maybe_truncate(content: str, max_length: int = 10000) -> str:
>     """Truncate long content and add marker."""
>     if len(content) > max_length:
>         return content[:max_length] + "\n<response clipped>"

### 13. technique: For models without native tool calling, the system prompt embeds the raw Python source of every file in tools/ as the tool spec, so tools the agent adds to itself become visible automatically; calls use a <tool_use> block.
file: `prompts/tooluse_prompt.py`
>     Prompt needed for LLMs without in-built tool calling.
file: `prompts/tooluse_prompt.py`
>     tool_file_contents = [open(file).read().strip() for file in tool_files]
>     tools_available = [f"```python\n{tool_content}\n```" for tool_content in tool_file_contents]
file: `llm_withtools.py`
>     system_message = f'You are a coding agent.\n\n{get_tooluse_prompt()}'

### 14. technique: Helpers for ensemble patch selection score a candidate by the fraction of tests marked PASSED in the agent's own regression-test run, and break ties with an o1 judge that compares the diffs and test reports.
file: `utils/eval_utils.py`
>     passed_count = sum([1 for v in test_report.values() if v == 'PASSED'])
>     total_count = len(test_report)
>     return passed_count / total_count if total_count > 0 else 0
file: `utils/eval_utils.py`
>     Use LLM as a tiebreaker to choose the best code diff.
file: `utils/eval_utils.py`
>         client = create_client('o1-2024-12-17')

### 15. finding: The initial (unimproved) DGM agent resolved 32 of 225 submitted Polyglot tasks, accuracy 0.142.
file: `initial_polyglot/metadata.json`
>         "accuracy_score": 0.142,
>         "total_resolved_instances": 32,
>         "total_submitted_instances": 225,
limits: none stated; single run of the starting agent; the model is not stated next to the number (the code default is Claude 3.5 Sonnet v2); per-task timeout 600 s for the agent and 120 s for the tests.

