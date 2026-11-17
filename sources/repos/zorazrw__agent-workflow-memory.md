---
repo: zorazrw__agent-workflow-memory
url: https://github.com/zorazrw/agent-workflow-memory
commit: 8c0ff8cd11d648c8fceb99e4e42f37e3b75381b1
studied: 2026-11-16
files_read: [README.md, mind2web/README.md, webarena/README.md, mind2web/prompt/instruction_abstract.txt, mind2web/prompt/one_shot_action.txt, webarena/prompt/instruction.txt, webarena/induce_rule.py, webarena/induce_prompt.py, webarena/pipeline.py, webarena/workflow/shopping.txt, webarena/autoeval/prompts.py, webarena/agents/legacy/agent.py, mind2web/workflow/retrieve.py, mind2web/online_induction.py, mind2web/pipeline.py, mind2web/memory.py, mind2web/utils/data.py]
---
Agent Workflow Memory (AWM) is the research code for inducing reusable "workflows" (common sub-routines with task-specific values abstracted out) from web-agent trajectories, offline from annotated training examples or online from the agent's own past runs, and feeding them back into the agent's context on WebArena and Mind2Web.

## Items

### 1. idea: Memory for agents should store reusable sub-routines with example-specific values abstracted out, not whole past trajectories; they can be induced offline from annotated examples or online from the agent's own experience.
file: `README.md`
> Agent Workflow Memory (AWM) proposes to induce, integrate, and utilize workflows via an agent memory.
> A workflow is usually a common sub-routine in solving tasks, with example-specific contexts being abstracted out.
file: `README.md`
> - *offline* (left): when additional (e.g., training) examples are available, agents induce workflows from ground-truth annotated examples
> - *online* (right): without any auxiliary data, agents induce workflows from past experiences on the fly.

### 2. technique: Workflow induction prompt: extract repeated action subsets across tasks as workflows of at least two steps, replace non-fixed values with named variables, keep invariant element ids, and avoid overlapping workflows.
file: `webarena/prompt/instruction.txt`
> Each workflow should be a commonly-reused sub-routine of the tasks. Do not generate similar or overlapping workflows. Each workflow should have at least two steps. Represent the non-fixed elements (input text, button strings) with descriptive variable names as shown in the example.
> Keep the values of invariant elements, e.g., id of "Search" or "Customers", as they will share and stay invariant across tasks.

### 3. technique: Online loop per task: run the agent with the current workflow file, judge the trajectory with an LLM evaluator, then re-induce the whole workflow file from all judged-successful runs; the file is appended to the system message.
file: `webarena/pipeline.py`
>         # step 2: run evaluation
>         process = Popen([
>             "python", "-m", "autoeval.evaluate_trajectory",
>             "--result_dir", f"results/webarena.{tid}"
>         ])
>         process.wait()
> 
>         # step 3: update workflow
file: `webarena/induce_prompt.py`
>                 record = json.load(open(record_path))
>                 if record[0]["rm"]:
>                     file_dirs.append(os.path.join(res_dir, f))
file: `webarena/agents/legacy/agent.py`
>         if self.flags.workflow_path is not None:
>             sys_msg += '\n\n' + open(self.flags.workflow_path).read()

### 4. technique: The LLM success judge has three outcomes, separating bot failure from tasks impossible in the environment, so the reward used to admit experiences into memory does not need ground truth.
file: `webarena/autoeval/prompts.py`
>     - task-possible-bot-success: The bot successfully executed the task.
>     - task-possible-bot-fail: The bot failed to execute the task.
>     - task-impossible: The task is impossible to execute in nature given the user intent and the environment. For example, if the user wants to buy a product that does not exist in the environment. You should carefully distinguish this from bot-fail.
file: `webarena/induce_rule.py`
>                         help="'gt': only use examples with gold reward, 'autoeval': use examples with autoeval reward.")

### 5. technique: Rule-based (non-LLM) induction keeps one successful example per task template and then one per abstract action signature (action names plus first argument), after dropping malformed click/fill steps.
file: `webarena/induce_rule.py`
>     selected_workflows = random_group_sample(template_dict, 1)
>     print(f"#{len(selected_workflows)} result dirs after template dedup..")
>     
>     # deduplicate by abstract trajectory
>     abstraj_dict = {}
>     for w in selected_workflows:
>         abs_traj = get_abstract_trajectory(w['action_list'])

### 6. instance: In the Mind2Web online setting the code re-induces workflows from every past result file with no success filter, unlike the WebArena path that gates on the LLM judge (unmeasured).
file: `mind2web/online_induction.py`
>     result_files = [os.path.join(args.results_dir, f) for f in os.listdir(args.results_dir)]
>     result_list = [get_trajectory(rf) for rf in result_files]

### 7. finding: AWM reports a 35.6% success rate on WebArena, described as state of the art at the time.
file: `README.md`
> We achieve the state-of-the-art result -- 35.6% success rate.
limits: none stated in the repo (model, trials and baseline comparison are only in a leaderboard image and the paper).
