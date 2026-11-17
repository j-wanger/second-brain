---
repo: sani903__InteractiveSWEAgents
url: https://github.com/sani903/InteractiveSWEAgents
commit: 00421fe393380d916b9a17b9874949a5c41528cc
studied: 2026-11-16
files_read: [README.md, evaluation/benchmarks/swe_bench/prompt.py, evaluation/benchmarks/swe_bench/base_run_infer.py, evaluation/benchmarks/swe_bench/hidden_run_infer.py, evaluation/benchmarks/swe_bench/interact_run_infer.py, evaluation/benchmarks/swe_bench/test_interactivity.py, evaluation/benchmarks/swe_bench/scripts/test_interactivity.sh, experiments/test_interactivity/interaction_stats.py, experiments/test_interactivity/claude_sonnet_interactivity_results_high.json, experiments/llm_as_judge/llm_judge.py, experiments/cosine_distance/generate_cosine_distances.py, experiments/file_resolve_rates/file_analysis.py, experiments/extracted_qa_pairs/num_ques.py, experiments/figures/box_plot.py, experiments/trajectory_visualizations/data_utils.py, experiments/trajectory_visualizations/visualize_results.py, docs/modules/usage/prompting/microagents-overview.md, docs/modules/usage/prompting/prompting-best-practices.md, microagents/knowledge/github.md, openhands/microagent/microagent.py]
deepened: 2026-11-16
---
Research code (an OpenHands fork) for the paper "Interactive Agents to Overcome Ambiguity in Software Engineering": SWE-bench runs where the agent gets an underspecified issue and may question an LLM-simulated user who holds the full issue. The repo holds the harness and raw per-instance results but states no aggregate numbers.

## Items

### 1. technique: Evaluate clarification with an LLM-simulated user who holds the full issue and hints while the agent sees only a summarized issue; the simulator answers at most 3 turns, then tells the agent to continue.
file: `evaluation/benchmarks/swe_bench/interact_run_infer.py`
> class FakeUser:
>     def __init__(self, issue, hints, files):
>         self.system_message = f"""
>         You are a GitHub user reporting an issue. Here are the details of your issue and environment:
file: `evaluation/benchmarks/swe_bench/interact_run_infer.py`
>         Your task is to respond to questions from a coder who is trying to solve your issue. The coder has a summarized version of the issue you have. Follow these rules:
>         1. If the coder asks a question that is directly related to the information in the issue you have, provide that information.
>         2. Always stay in character as a user reporting an issue, not as an AI assistant.
>         3. Keep your responses concise and to the point.
>         4. The coder has limited turns to solve the issue. Do not interact with the coder beyond 3 turns.
file: `evaluation/benchmarks/swe_bench/interact_run_infer.py`
>     def generate_reply(self, question):
>         if self.turns > 3:
>             return 'Please continue working on the task. Do NOT ask for more help.'
>         self.chat_history.append({'role': 'user', 'content': question.content})
>         response = client.chat.completions.create(
>             model='gpt-4o-2024-05-13', messages=self.chat_history
>         )

### 2. technique: Isolate the value of interaction with three run settings on the same tasks: full issue, hidden (summarized issue, no answers), and interact (summarized issue plus simulated user).
file: `README.md`
> - `evaluation/benchmarks/swe_bench/scripts/{base/hidden/interact}_run_infer.sh` – Main script to run inference experiments for evaluating impact of interaction.
file: `evaluation/benchmarks/swe_bench/base_run_infer.py`
>             f'{instance.original_issue}\n'
file: `evaluation/benchmarks/swe_bench/hidden_run_infer.py`
> def fake_user_response(state: State) -> str:
>     return 'Please continue working on the task.'
file: `evaluation/benchmarks/swe_bench/interact_run_infer.py`
>             'I have not provided all the necessary details about the issue and I have some hidden details that are helpful. Please ask me specifc questions using non-code commands to gather the relevant information that I have to help you solve the issue. Ensure you have all the details you require to solve the issue.\n'
>             'You have a limited number of turns. Do NOT interact with me more than three times so as to maximize the number of turns you have to work on the solution.\n'

### 3. technique: Measure ambiguity detection as binary classification: prompt the agent with low, medium or high encouragement to ask, compare whether it asked against a gold underspecified label, and report precision, recall, F1 and accuracy.
file: `evaluation/benchmarks/swe_bench/test_interactivity.py`
>             # Uncomment for different levels of encouragement
>             # 'Ensure you have all the necessary information to proceed. If any part of the issue is unclear or lacks critical details, ask targeted, concise questions to clarify. If everything is clear, you can move ahead without asking unnecessary questions.\n'
file: `evaluation/benchmarks/swe_bench/test_interactivity.py`
>             'Your success depends on having all relevant details to solve the issue effectively. Whenever you encounter unclear or missing information, proactively ask questions to fill those gaps. Even minor ambiguities can affect the outcome, so always prioritize clarifying questions. Avoid questions only when you are 100% certain no further clarification is needed. Interact, if required, in a separate message then wait for my response.\n'
file: `experiments/test_interactivity/interaction_stats.py`
>     precision = gold_1_output_1 / (gold_1_output_1 + (total_gold_0 - gold_0_output_0))
>     recall = gold_1_output_1 / total_gold_1

### 4. technique: Score the quality of an agent's clarifying questions by the information the answers add: an LLM judge rates new relevant detail 1-5, and an embedding cosine distance compares the issue alone against issue plus answer.
file: `experiments/llm_as_judge/llm_judge.py`
>     prompt = f"""Evaluate the following answer on a scale of 1–5 based on how much new and relevant details it adds to the given GitHub issue, which would help make solving the issue easier. 
file: `experiments/cosine_distance/generate_cosine_distances.py`
>                 ps_a_embedding = get_embedding(problem_statement + " " + an)
file: `experiments/cosine_distance/generate_cosine_distances.py`
>             similarity = cosine_similarity([ps_embedding], [ps_a_embedding])[0][0]
>             difference_score = 1 - similarity

### 5. technique: Attribute the value of interaction to localization: split resolve rate by whether the simulated user's merged answers name any file the gold patch touches (regex over gold file list), and compare the two rates.
file: `experiments/file_resolve_rates/file_analysis.py`
>     file_list = files_mapping.get(instance_id, [])
>     file_pattern = create_file_regex(file_list)
>     merged_answer_text = " ".join(answers)
file: `experiments/file_resolve_rates/file_analysis.py`
> resolved_with_match = results_df[results_df['file_match_count'] == 1]['resolved'].mean()
> resolved_without_match = results_df[results_df['file_match_count'] == 0]['resolved'].mean()

### 6. technique: Keyword-triggered knowledge injection (OpenHands microagents): markdown files with YAML frontmatter list trigger words; a case-insensitive substring match in the user message loads that file's guidance, and one with no triggers is always included.
file: `openhands/microagent/microagent.py`
>     def match_trigger(self, message: str) -> str | None:
>         """Match a trigger in the message.
>
>         It returns the first trigger that matches the message.
>         """
>         message = message.lower()
>         for trigger in self.triggers:
>             if trigger.lower() in message:
>                 return trigger
>         return None
file: `docs/modules/usage/prompting/microagents-overview.md`
> - <Optional keywords triggering the microagent. If triggers are removed, it will always be included>
