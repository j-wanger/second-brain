---
repo: Human-Agent-Society__reef
url: https://github.com/Human-Agent-Society/reef
commit: 8e9d17dad2381af77652f503eefb7ad666b9ddc2
studied: 2026-11-16
files_read: [README.md, recipes/meta_harness/RESULTS.md, recipes/meta_harness/examples/terminal_bench/README.md, recipes/gepa/examples/aime/README.md, recipes/ace/README.md, recipes/ace/method.py, recipes/reasoning_bank/README.md, recipes/reasoning_bank/method.py, recipes/tttd/examples/guidance_ttt/results/README.md, reef/harness/tree/checks.py, reef/evaluation/harness/policy.py, reef/evaluation/harness/history.py, reef/evaluation/harness/evaluator.py]
---
Reef is infrastructure for continually self-improving agents: it serves agent requests through an OpenAI/Anthropic-compatible proxy, links later feedback reports to the recorded interactions by receipt, and turns that feedback into either weight updates or edits to a versioned harness tree (prompts, rules, skills), gated by an evaluation policy before release. Recipes port published methods (ACE, ReasoningBank, GEPA, Meta-Harness) onto that loop and report reproduction results.

## Items

### 1. finding: Meta-Harness reproduction on 30 hard Terminal-Bench tasks (60 trials per measurement): Reef's search went 20/60 baseline to 23/60 at iteration 1; upstream never beat its 24/60 baseline; fresh remeasurement gave 22/60 (36.67%) vs 21/60 (35.00%).
file: `recipes/meta_harness/RESULTS.md`
> | Baseline | 20/60 | Start with baseline | 24/60 | Start with baseline |
> | Iteration 1 | 23/60 | Select iteration 1 | 22/60 | Keep baseline |
file: `recipes/meta_harness/RESULTS.md`
> Evaluating the chosen harnesses again, with two fresh repeats on the same tasks,
> gave **22/60 (36.67%) for Reef's iteration 1** and **21/60 (35.00%) for upstream's
> baseline**. These results did not feed back into search and are not a held-out
> task evaluation. Two infrastructure losses were replaced, one per arm; no
file: `recipes/meta_harness/RESULTS.md`
> This is a method reproduction on 30 tasks, with shared API, sandbox, and verifier
> adaptations. It is not the paper's full benchmark or an unmodified upstream
> performance reference. The local campaign measured the baseline once and only
limits: 30 tasks x 2 repeats, baseline plus four iterations per arm, one search per arm; target gpt-5.6-luna, proposer gpt-5.6-sol; same vanilla baseline scored 20/60 vs 24/60 in the two arms (run-to-run noise exceeds the claimed gain); remeasurement is on the same tasks, not held out; measured with a local runner before the shared adapter supported the harness format.

### 2. finding: Prompt-optimizer comparisons flip sign across seeds: on AIME, Reef's GEPA port beat upstream GEPA by 8.67 points at seed 0 and trailed by 2.00 at seed 1 (means +16.00 pp vs +12.67 pp), so the authors call the difference sampling.
file: `recipes/gepa/examples/aime/README.md`
> | | upstream mean | | | +12.67 pp |
> | | this method mean | | | +16.00 pp |
file: `recipes/gepa/examples/aime/README.md`
> differently from run to run. This method is 8.67 points above upstream at seed
> 0 and 2.00 below it at seed 1, and a difference that changes sign between seeds
> is sampling. The frozen column is the yardstick, being the same seed prompt in
file: `recipes/gepa/examples/aime/README.md`
> held fixed. Every run produced four candidates and consumed 198 metric calls.
> The runs pair by seed: at a given seed both arms reflect on the same training
> problems in the same order. The method's two runs predate the current driver;
> a fresh run on it is pending.
limits: two seeds, four runs total, 198 metric calls each; the method's runs predate the current driver and a fresh run is pending; the identical frozen seed prompt itself scored between 36 and 47 of 150 across runs.

### 3. technique: ACE playbook as context memory: per trace, a Reflector tags existing bullets helpful/harmful and a Curator proposes ADD bullets; code (not a model) merges, drops exact duplicates, prunes bullets whose harmful count exceeds helpful by 2, and caps at 100.
file: `recipes/ace/method.py`
>     max_bullets: int = config_option(100, help="The most bullets that the playbook keeps.")
>     prune_margin: int = config_option(
>         2, help="Remove a bullet when its harmful count exceeds its helpful count by this many or more."
>     )
file: `recipes/ace/method.py`
>         pruned = playbook.pruned(settings.prune_margin)
>         kept = pruned.capped(settings.max_bullets)
file: `recipes/ace/README.md`
> - **No labels, weak signal.** The paper notes that without labels or reliable feedback, the playbook can learn
>   wrong lessons. The harmful counts and an evaluation policy limit that risk; they do not remove it.

### 4. technique: Screen self-written memory before it reaches every future session: learned bullets or memory items whose text looks like a credential or an instruction override are refused, because the harness tree is read by all later runs.
file: `recipes/reasoning_bank/method.py`
>                 # The tree is served to every session: a credential would leak, and an instruction override would
>                 # speak to every later run.
>                 written = "\n".join((item.title, item.description, item.content))
>                 if secret_shaped(written) or directive_shaped(written):
file: `reef/harness/tree/checks.py`
> def directive_shaped(text: str) -> bool:
>     """Whether a saved task contains instruction-override phrasing or a chat-template control token."""
>     return DIRECTIVE_TEXT.search(text) is not None

### 5. technique: ReasoningBank memories served as Agent Skills: a judge labels unscored runs, an extractor writes strategy (success) or lesson (failure) items, each becomes skills/rb-<slug>/SKILL.md whose description is the retrieval key; the bank keeps 50 items, oldest out.
file: `recipes/reasoning_bank/README.md`
> The harness does the retrieval. It lists the name and the description of every skill, and the agent opens the
> skills that fit its task (progressive disclosure). So the description works as the retrieval key, and the
> extractor prompt asks for a description that names the situation, not the solution. Every Reef adapter renders
file: `recipes/reasoning_bank/method.py`
>     max_items: int = config_option(50, help="The most items the bank keeps; the oldest go first. 0 sets no limit.")

### 6. technique: Gate each harness edit with a publication policy: `compare` scores candidate and current tree on the same (task, repeat) pairs and publishes only if wins minus losses (or mean gap) exceeds min_margin, dropping pairs with an infrastructure failure; `floor` and `none` are weaker gates.
file: `reef/evaluation/harness/policy.py`
> ``compare``
>     Score the candidate and the head tree on the same (task, repeat) pairs.
>     ``statistic: wins`` keeps the candidate when wins minus losses exceed
>     ``min_margin``, by ``compare_scores``: a pair with a failed run is
>     dropped. ``statistic: mean`` keeps it when its mean exceeds the head's
>     mean by more than ``min_margin``, by ``mean_score``: each mean averages
>     the runs that did not fail. The head's scores usually come from the
>     score cache.

### 7. technique: Runs are a score cache keyed by tree, task, repeat and evaluation context (models, adapter, binary, scorer, executor), so the incumbent is not re-run each step and a change of context starts a fresh cache.
file: `reef/evaluation/harness/history.py`
> The runs are the score cache. A run of the same tree, task, repeat
> and evaluation context runs again only when the earlier one failed (the
> environment could not run it); the latest one that did not fail is the cached
> one.
file: `recipes/gepa/examples/aime/README.md`
>   it means upstream. A change of the evaluation context starts a new cache.

### 8. instance: Keep the evolved harness tree outside the project the agent works in, since a session can write files there and change what the next session runs. (unmeasured)
file: `README.md`
> Write the tree outside the project the agent works in: a session can write
> files in its project, so a tree there could change what the next session
> runs. [Evolve agent prompts, rules, and skills](https://reefinfra.ai/docs/user-guide/evolve-your-harness/)
