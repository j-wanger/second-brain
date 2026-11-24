---
repo: jameskomo__config-drift-checker
lens: coverage
---
## Items

### technique: config-drift-checker's case-miner stages skill-eval cases from real local transcripts: missed triggers the user later corrected, and near-miss false fires, anonymised and held outside the eval dir until a person accepts them
file: `docs/eval-format-and-runner.md`
> `usage-check` can tell you that your suite tests prompts nobody writes. `case-miner` pulls the prompts
> people did write out of your local transcripts and stages them as cases for you to review.
>
> | candidate | picked when | grader |
> |---|---|---|
> | trigger | the skill fired on the prompt | `skill-fired.md`: `tool_used: Skill`, `min: 1`, `arm: with-only` |
> | missed trigger | it did not fire, the prompt matches the skill, and within 3 turns (2 hours) the user typed `/<skill>`, named the skill, or corrected the agent | `skill-fired.md` |
> | near-miss negative | it fired, and within 2 turns the user said it was the wrong skill or irrelevant | `skill-not-fired.md`: `min: 0`, `max: 0`, `arm: both` |
file: `docs/eval-format-and-runner.md`
> The heuristics are deliberately narrow: a missed trigger needs a later signal from the user, so a
> skill that silently failed to fire with no follow-up is not found, and the correction and complaint
> phrases are English only. The anonymiser is pattern based; read every prompt before you accept it.
decision: evaluation/8 (mechanism): Carries out 'bad real runs become test cases' in code: user corrections mark the failed runs, and mined cases need review before they run.
