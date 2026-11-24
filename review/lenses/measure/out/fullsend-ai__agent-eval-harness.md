---
repo: fullsend-ai__agent-eval-harness
lens: measure
docs_read: [README.md]
---
## Items

### finding: When an LLM judge's system prompt asked for a [1, 5] score but its rubric stated another scale, the rubric usually won: in one 1,449-sample corpus every value was already on the rubric's declared scale.
file: `README.md`
> LLM judges with a non-default `score_range` were previously asked for a `[1, 5]` score regardless of what they declared, and nothing checked the answer
file: `README.md`
> How much a mean moves depends on the rubric: a prompt that already stated "0-2" was often answered on 0-2 anyway, since the rubric text competes with the system prompt and usually wins — in one 1,449-sample corpus every value was already on the declared scale. A rubric that left the scale to the config will move more, and in either direction.
limits: one corpus, judge model not stated; reported in an upgrade note, not a designed experiment; the README warns not to compare pre- and post-upgrade runs and that rubrics leaving the scale to the config will shift more.
