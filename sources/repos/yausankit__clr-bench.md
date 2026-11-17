---
repo: yausankit__clr-bench
url: https://github.com/yausankit/clr-bench
commit: 098d2a36cc9cd362ffd63208b998c30376ea3fbe
studied: 2026-11-16
files_read: [README.md, prompts/README.md, prompts/lesson.txt, methods/README.md, methods/hint/methods_r3.py, harness/variants.py, harness/runtime/self/common.py, harness/runtime/self/bridge.py, harness/runtime/self/evaluator.py, paper_figures/figures/make_variants_table.py, paper_figures/data/update_text_variants.json, paper_figures/data/state_annotation.json, paper_figures/data/retention.json, paper_figures/data/plain_feedback.json, paper_figures/data/gepa_explicit.json]
---
CLR-Bench, a benchmark for self-evolving agents (ACE, GEPA, Dynamic Cheatsheet, Training-Free GRPO, EvoSkill, ReasoningBank) that rewrite a persistent state from feedback: each curriculum level adds a hidden rule whose class is a real-world named grouping, practice feedback reveals one member and one non-member, and the test checks unseen members and look-alikes.

## Items

### 1. idea: To test whether a self-evolving agent learns a rule rather than memorizing corrections, make practice passable by an exception list and test on members it never saw
file: `README.md`
> - **Practice can be passed by an exception list**, but only an agent that infers the category handles the test.
file: `README.md`
> Self-evolving agents rewrite a persistent state (a playbook, a prompt, a skill library, a memory bank) from feedback.
> Do they learn a rule nobody told them, or do they only write down each correction as an exception?

### 2. finding: On GPT-6-Luna, self-evolving methods gain at most 5 points over the frozen agent (47.8) and trail raw practice history on unseen members (6-12% vs 20%); a fixed lesson in the update step adds 14.5-16.5 points
file: `README.md`
> 1. With GPT-6-Luna, the methods barely learn: the best gain at most 5 points over the frozen agent and exclude only
>    6-12% of the unseen members, fewer than the raw history (20%). The lesson lifts them by 14.5-16.5 points.
file: `README.md`
> | Frozen agent | 47.8 | - | 32.5 | - |
> | History (raw practice) | 52.3 | 63.5 | 70.3 | 83.8 |
> | ACE | 52.5 | 67.0 | 78.3 | 81.3 |
> | Dynamic Cheatsheet | 52.8 | **68.3** | **78.5** | **84.0** |
file: `README.md`
> Average test accuracy (%, levels 1-4, 20 chains).
limits: 20 chains, 4 levels each, instance version 0 only ("The paper uses levels 1-4 and instance version 0 of every chain"); two base models with high reasoning effort; rep1 run layout suggests one repetition per condition.

### 3. finding: Learned states record corrections as exceptions: the revealed member appears in 75-98% of final states while the class name almost never does
file: `README.md`
> 2. Their states record corrections as exceptions: the revealed member appears in 75-98% of the final states, the
>    class name almost never.
limits: none stated

### 4. finding: Learning from feedback grows with the base model: on GPT-6-Sol, ACE (78.3) and Dynamic Cheatsheet (78.5) beat raw history (70.3) without the lesson, while ReasoningBank (24.8) falls below the frozen agent (32.5)
file: `README.md`
> 3. Learning grows with the base model: with GPT-6-Sol, ACE and Dynamic Cheatsheet learn from feedback alone (78%)
>    and surpass the raw history.
file: `README.md`
> | Frozen agent | 47.8 | - | 32.5 | - |
> | History (raw practice) | 52.3 | 63.5 | 70.3 | 83.8 |
> | ACE | 52.5 | 67.0 | 78.3 | 81.3 |
> | Dynamic Cheatsheet | 52.8 | **68.3** | **78.5** | **84.0** |
file: `README.md`
> | ReasoningBank | 33.5 | 30.0 | 24.8 | 20.8 |
limits: two base models only; same chain set as item 2.

### 5. finding: The convention part of the lesson carries the gain, not the procedure: ACE on GPT-6-Luna scores 71.5 with the convention alone, 72.0 with the whole lesson, 55.0 with the procedure alone, whose states hold exceptions in 86.2% of cases
file: `paper_figures/data/update_text_variants.json`
>  "lessn": {
>   "ace": {
>    "acc": 72.0,
file: `paper_figures/data/update_text_variants.json`
>  "convn": {
>   "ace": {
>    "acc": 71.5,
file: `paper_figures/data/update_text_variants.json`
>  "procn": {
>   "ace": {
>    "acc": 55.0,
file: `paper_figures/data/state_annotation.json`
>  "luna/procn/ace": {
>   "exact": 6.2,
>   "broader": 1.2,
>   "other_group": 1.2,
>   "attribute": 2.5,
>   "exceptions": 86.2,
file: `paper_figures/figures/make_variants_table.py`
> """Appendix table: text added to the update step of ACE and Dynamic Cheatsheet on GPT-6-Luna (procedure only, convention
limits: n = 80 per arm (the file's "n" field); all variants under the neutral heading "UPDATE NOTE"; GPT-6-Luna only.

### 6. technique: A fixed lesson is appended to every update-step input of each method under a "VERIFIED LESSON (correct, from the task designers):" heading; a variant script swaps the heading or limits it to level 1
file: `methods/hint/methods_r3.py`
>     question += released_reference_blocks(history) + "\nOWN_HISTORY_WITH_VERDICTS:\n" + compact(history) + "\nVERIFIED LESSON (correct, from the task designers):\n" + HINT_TEXT
file: `harness/variants.py`
>   convl1  the convention under "UPDATE NOTE:" at level 1 only, and no added text from level 2 on
file: `prompts/lesson.txt`
> Write that category by name into your notes together with the label.

### 7. technique: Learned state enters the solver as a method-specific section appended to the system prompt (playbook, cheatsheet, skills list, experiences)
file: `harness/runtime/self/common.py`
> def persona(task,method,state):
>  """System prompt for the solver: the task's system text plus what the learned state contributes."""
>  text=task['system']
>  if method=='gepa' and state.get('text'):text+='\nLearned guidance:\n'+state['text']
>  if method=='ace' and state['memory'].strip()!=EMPTY.strip():text+='\nLearned playbook:\n'+state['memory']

### 8. technique: Agent-written candidate programs run in a Docker container with no network, read-only root, all capabilities dropped, 2g memory and 128 pids
file: `harness/runtime/self/evaluator.py`
>  cmd=['docker','run','-i','--name',name,'--label','clrbench.eval=1','--network','none','--read-only','--cap-drop','ALL','--security-opt','no-new-privileges','--memory','2g','--pids-limit','128','--user',f'{os.getuid()}:{os.getgid()}','--tmpfs','/tmp:rw,noexec,size=128m','--env','PYTHONDONTWRITEBYTECODE=1','--env','PYTHONUTF8=1','--env',f'CLRSYNTH_SPLIT={split}','--mount',f'type=bind,src={work.resolve()},dst=/work,readonly','--mount',f'type=bind,src={out.resolve()},dst=/out','--workdir','/tmp','python:3.12-slim','python','/work/adapter.py']
