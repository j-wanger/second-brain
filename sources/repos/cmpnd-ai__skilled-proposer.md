---
repo: cmpnd-ai__skilled-proposer
url: https://github.com/cmpnd-ai/skilled-proposer
commit: 7876f2d3749cbb1bc50f87f438afcbb26ecc61d3
studied: 2026-11-16
files_read: [README.md, src/skilled_proposer/signatures.py, src/skilled_proposer/proposer.py, src/skilled_proposer/compaction.py, src/skilled_proposer/code_proposer.py, benchmarks/committee/ablations.py, benchmarks/committee/report.py, benchmarks/committee/recorder.py, skills/prompt-engineering/SKILL.md, skills/prompt-engineering/references/eval-design.md]
---
A custom instruction proposer for DSPy's GEPA reflective prompt optimizer: a meta-prompt that pushes the reflection model to generalize rather than memorize training examples, plus reference skills, length caps, a cross-iteration proposal journal and compaction of agent trajectories. The repo has a benchmark harness with ablations but reports no results.

## Items

### 1. idea: An automatic prompt optimizer that copies entities, numbers and answers from training traces into the instruction overfits; the meta-prompt should demand rules that transfer to unseen inputs
file: `README.md`
> The stock proposer tells the reflection model to include "niche and domain specific factual information" from those traces in the new instruction. This helps with some tasks, but it can copy entities, numbers, and answers from your training examples into the prompt, and the prompt might perform worse on inputs it has never seen.
file: `README.md`
> The built-in code proposer's prompt does not warn the reflection model against memorizing the training set, and with code the risk is worse than with instructions. The model can write a branch that matches one training input and returns its answer.

### 2. technique: Reflection meta-prompt with a fixed procedure (infer the task, since the student sees only the instruction; diagnose each failure into a general rule; rewrite) and an explicit rule that example entities belong to the examples, not the task
file: `src/skilled_proposer/signatures.py`
>     1. Infer the task. From the inputs, outputs, and current instruction,
>        work out what the task is: the input format, what a correct output
>        looks like, and the conventions of the domain. The assistant will see
>        only your instruction — never these examples — so the instruction
>        must teach the task completely on its own.
file: `src/skilled_proposer/signatures.py`
>     these examples belong to the examples, not the task — a description of
>     correct output like "a single ISO-8601 date" transfers; the date itself
>     does not.

### 3. technique: Proposal journal gives the stateless proposer memory across optimizer iterations: entries record each proposal and whether it was later chosen as a parent, and every 5 closed entries the LM distills them into task-level lessons placed at the top of later prompts
file: `src/skilled_proposer/proposer.py`
>         for e in self.journal.entries:
>             if e.accepted is None and candidate.get(e.component) == e.proposed_text:
>                 e.accepted = True
>                 e.reason = f"Chosen as the parent in iteration {self._iteration}."
>         self.journal.close(self._iteration - 1)
>         if self.distill_every and self.journal.closed_since_distill >= self.distill_every:
>             self._distill()
file: `src/skilled_proposer/signatures.py`
>     optimizer accepted and which it rejected on this task. Each lesson must
>     apply to future proposals, not to one entry. Do not mention specific
>     examples, entities, or numbers from the task. Keep lessons that still
file: `README.md`
>     distill_every=5,               # entries between lesson distillations
file: `README.md`
> Every `distill_every` closed entries, the proposer asks the reflection model to condense the whole journal into a short list of lessons about which kinds of changes this task rewards. The lessons lead every later prompt, above the entries. A failed distillation keeps the prior lessons.

### 4. technique: Length cap enforced in three layers: a stated limit in the prompt, then one LM compression pass that must preserve every rule, then hard word truncation
file: `src/skilled_proposer/proposer.py`
>     def _enforce_length(self, text: str) -> str:
>         if self._within_budget(text):
>             return text
>         # One compression attempt with the LM.
file: `src/skilled_proposer/signatures.py`
>     """Shorten the instruction to fit within the stated limit. Preserve every
>     strategy, rule, and constraint; cut redundancy and verbosity. Do not add
>     new content. Output only the shortened instruction."""

### 5. technique: Agent trajectories in reflection examples are compacted: tool results keep their first 500 characters with a cut marker, thoughts and tool calls stay whole, repeated long inputs are written once, and over a token budget caps halve to floors (100/200) before trailing examples are dropped
file: `README.md`
> - Thoughts, tool names, tool arguments, and code are kept in full.
> - Each tool result keeps its first `observation_chars` characters, 500 by default. A marker says how many characters were cut.
file: `src/skilled_proposer/compaction.py`
>     return f"{text[:limit]} [{len(text) - limit:,} of {len(text):,} characters cut]"
file: `src/skilled_proposer/compaction.py`
> _OBSERVATION_FLOOR = 100
> _FIELD_FLOOR = 200
file: `src/skilled_proposer/compaction.py`
>         while tokens > budget and (obs > _OBSERVATION_FLOOR or cap > _FIELD_FLOOR):
>             obs = _halve(obs, _OBSERVATION_FLOOR)
>             cap = _halve(cap, _FIELD_FLOOR)
>             out = _compact_all(kept, obs, cap)
>             tokens = count_tokens(render(out))
>         while tokens > budget and len(kept) > 1:
file: `src/skilled_proposer/compaction.py`
>                 inputs[k] = f"(same as Example {seen})"

### 6. technique: Proposed program source is checked structurally before use (must parse and define a class with a forward method); a failed proposal keeps the current source, while provider errors always propagate so a dead key fails the run
file: `src/skilled_proposer/code_proposer.py`
>     if not has_forward:
>         return "proposed source defines no class with a forward method"
file: `README.md`
> Either way, LM/provider errors (`LMError`) always propagate, so a dead API key fails the run instead of silently keeping unchanged text for the whole run.

### 7. instance: Skill subfolders are not auto-loaded into a plain LM call; the developer picks the reference files known to apply before the run, since inlining a whole skill folder grows every call (unmeasured)
file: `README.md`
> Loading a skill directory reads only its `SKILL.md`. Files in subfolders such as `models/` or `references/` are not loaded. This is deliberate. An agent browsing a skill can open those files when it needs them, but GEPA calls the proposer in a plain LM call with no filesystem, many times per run.
file: `README.md`
> Each entry becomes its own `<skill>` block in the reflection prompt. Pass only the files that apply to your run. Inlining a whole skill folder would grow every proposal call for no benefit.
