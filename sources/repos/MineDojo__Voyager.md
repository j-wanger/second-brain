---
repo: MineDojo__Voyager
url: https://github.com/MineDojo/Voyager
commit: 55e45a880755d0c8c66ca7fb5fe7962ac8974f89
studied: 2026-11-16
files_read: [README.md, FAQ.md, skill_library/README.md, voyager/voyager.py, voyager/agents/skill.py, voyager/agents/action.py, voyager/agents/critic.py, voyager/agents/curriculum.py, voyager/prompts/action_template.txt, voyager/prompts/critic.txt, voyager/prompts/curriculum.txt, voyager/prompts/skill.txt, voyager/prompts/curriculum_qa_step1_ask_questions.txt]
---
Voyager is a GPT-4 lifelong-learning agent for Minecraft built from an automatic curriculum agent, an action agent that writes JavaScript programs, a critic agent for self-verification, and a growing skill library of verified programs retrieved by embedding search.

## Items

### 1. technique: Skill library as procedural memory: a program is stored only after the critic marks the task successful; an LLM writes a description, the description is embedded, and top-k (default 5) skills are retrieved by task context into the next system prompt.
file: `voyager/voyager.py`
>             if info["success"]:
>                 self.skill_manager.add_new_skill(info)
file: `voyager/agents/skill.py`
>         self.vectordb.add_texts(
>             texts=[skill_description],
>             ids=[program_name],
>             metadatas=[{"name": program_name}],
>         )
file: `voyager/voyager.py`
>         skill_manager_retrieval_top_k: int = 5,

### 2. technique: Iterative prompting with a fixed two-message context: each round rebuilds [system, human] from scratch, where the human message carries only the last code, execution error, chat log, current state and critic critique; up to 4 retries per task.
file: `voyager/voyager.py`
>             human_message = self.action_agent.render_human_message(
>                 events=events,
>                 code=parsed_result["program_code"],
>                 task=self.task,
>                 context=self.context,
>                 critique=critique,
>             )
>             self.last_events = copy.deepcopy(events)
>             self.messages = [system_message, human_message]
file: `voyager/voyager.py`
>         action_agent_task_max_retries: int = 4,

### 3. technique: Self-verification by a separate critic LLM that sees only the post-execution state and task, and must return JSON with reasoning, success and a critique that is fed back to the action agent.
file: `voyager/prompts/critic.txt`
> You are required to evaluate if I have met the task requirements. Exceeding the task requirements is also considered a success while failing to meet them requires you to provide critique to help me improve.
file: `voyager/prompts/critic.txt`
> You should only respond in JSON format as described below:
> {
>     "reasoning": "reasoning",
>     "success": boolean,
>     "critique": "critique",
> }

### 4. instance: The curriculum is told to propose only tasks the critic can verify from player state, banning placing, building, planting and trading tasks that need visual confirmation. (unmeasured)
file: `voyager/prompts/curriculum.txt`
> 8) Tasks that require information beyond the player's status to verify should be avoided. For instance, "Placing 4 torches" and "Dig a 2x1x2 hole" are not ideal since they require visual confirmation from the screen. All the placing, building, planting, and trading tasks should be avoided. Do not propose task starting with these keywords.

### 5. technique: Context warm-up: curriculum observation fields enter the prompt only after a per-field count of completed tasks (e.g. context 15, biome 10), and once unlocked are included at random with probability 0.8.
file: `voyager/agents/curriculum.py`
>             "context": 15,
>             "biome": 10,
file: `voyager/agents/curriculum.py`
>         for key in self.curriculum_observations:
>             if self.progress >= self.warm_up[key]:
>                 if self.warm_up[key] != 0:
>                     should_include = random.random() < 0.8
>                 else:
>                     should_include = True

### 6. technique: Semantic answer cache for self-generated questions: each new question is embedded and, if the nearest cached question has distance under 0.05, the cached answer is reused instead of calling the LLM.
file: `voyager/agents/curriculum.py`
>                 if docs_and_scores and docs_and_scores[0][1] < 0.05:
>                     question_cached = docs_and_scores[0][0].page_content
>                     assert question_cached in self.qa_cache
>                     answer_cached = self.qa_cache[question_cached]

### 7. technique: Structural validation of generated code before execution: parse with Babel, require a final async function taking exactly one `bot` argument; on failure retry 3 times and return the parse error as a string that triggers another attempt.
file: `voyager/agents/action.py`
>         retry = 3
file: `voyager/agents/action.py`
>                 assert (
>                     len(main_function["params"]) == 1
>                     and main_function["params"][0].name == "bot"
>                 ), f"Main function {main_function['name']} must take a single argument named 'bot'"
file: `voyager/agents/action.py`
>         return f"Error parsing action response (before program execution): {error}"

### 8. finding: Voyager obtains 3.3x more unique items, travels 2.3x longer distances and unlocks tech-tree milestones up to 15.3x faster than prior SOTA, and reuses its skill library in a new world.
file: `README.md`
> in playing Minecraft. It obtains 3.3× more unique items, travels 2.3× longer
> distances, and unlocks key tech tree milestones up to 15.3× faster than prior SOTA.
limits: none stated in the repo; setup, baselines and trial counts are in the paper; README says the backbone is GPT-4 via blackbox queries.

### 9. finding: About 160 iterations with GPT-4 cost around 50 USD; GPT-3.5 is not recommended for code quality and context length, and needs skill retrieval top-k at most 2 to fit the prompt.
file: `FAQ.md`
> Using Voyager for approximately 160 iterations using GPT-4 will cost you around 50 USD.
file: `FAQ.md`
> If you insist on using GPT-3.5, it is essential to configure it with `skill_manager_retrieval_top_k` ≤ 2 to reduce the context length of the prompt.
limits: none stated; an approximate figure, no breakdown or date given.
