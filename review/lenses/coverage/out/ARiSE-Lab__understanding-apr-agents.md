---
repo: ARiSE-Lab__understanding-apr-agents
lens: coverage
---
## Items

### finding: On 415 SWE-bench Verified instances with GPT-4o agents, gold diff size rose from 18.8 (Easy) to 102.6 (Hard), while MASAI's patches rose only from 23.1 to 41.2 and Agentless's from 19.6 to 28.9
file: `submission/results/T5_gpt4o_hunk_stats.md`
> # GPT-4o Backbone: Controlled Hunk Analysis
>
> Analysis of patch characteristics across 4 agents using GPT-4o as the backbone LLM.
> Uses **415 common attempted instances** where all agents generated a patch.
>
> ## Ground Truth Reference
> | Category    | # Tasks | Diff Size | Files Edit | Files Add | Repro Files | # Hunks | Hunk Size |
> |-------------|---------|-----------|------------|-----------|-------------|---------|-----------|
> | All         | 415     | 38.0      | 1.25       | 0.00      | 0.00        | 2.40    | 12.93     |
> | Resolved    | 47      | 20.3      | 1.04       | 0.00      | 0.00        | 1.45    | 10.06     |
> | Easy        | 162     | 18.8      | 1.02       | 0.00      | 0.00        | 1.35    | 10.05     |
> | Moderate    | 214     | 37.9      | 1.28       | 0.00      | 0.00        | 2.43    | 14.27     |
> | Hard        | 36      | 102.6     | 2.03       | 0.03      | 0.00        | 5.31    | 17.69     |
> | Very hard   | 3       | 303.7     | 2.00       | 0.00      | 0.00        | 22.33   | 15.97     |
>
> ## Agent Statistics
>
> ### MASAI (GPT-4o)
> | Category    | # Tasks | Diff Size | Files Edit | Files Add | Repro Files | # Hunks | Hunk Size |
> |-------------|---------|-----------|------------|-----------|-------------|---------|-----------|
> | All         | 415     | 29.1      | 1.05       | 0.00      | 0.00        | 1.89    | 13.57     |
> | Resolved    | 148     | 23.7      | 1.03       | 0.00      | 0.00        | 1.66    | 12.31     |
> | Easy        | 162     | 23.1      | 1.03       | 0.00      | 0.00        | 1.56    | 12.24     |
> | Moderate    | 214     | 31.3      | 1.06       | 0.00      | 0.00        | 2.01    | 14.19     |
> | Hard        | 36      | 41.2      | 1.08       | 0.00      | 0.00        | 2.42    | 15.84     |
> | Very hard   | 3       | 57.3      | 1.00       | 0.00      | 0.00        | 4.33    | 13.33     |
>
> ### Agentless (GPT-4o-1120)
> | Category    | # Tasks | Diff Size | Files Edit | Files Add | Repro Files | # Hunks | Hunk Size |
> |-------------|---------|-----------|------------|-----------|-------------|---------|-----------|
> | All         | 415     | 22.6      | 1.09       | 0.00      | 0.00        | 1.37    | 11.82     |
> | Resolved    | 163     | 19.2      | 1.02       | 0.00      | 0.00        | 1.21    | 10.99     |
> | Easy        | 162     | 19.6      | 1.02       | 0.00      | 0.00        | 1.27    | 10.50     |
> | Moderate    | 214     | 23.5      | 1.12       | 0.00      | 0.00        | 1.38    | 12.36     |
> | Hard        | 36      | 28.9      | 1.28       | 0.00      | 0.00        | 1.61    | 14.06     |
> | Very hard   | 3       | 42.3      | 1.00       | 0.00      | 0.00        | 2.67    | 17.17     |
limits: Descriptive table, no test; GPT-4o backbone only; Easy/Moderate/Hard are SWE-bench Verified annotator time buckets (the repo does not define them here); Very hard has 3 tasks; agent patch sizes include unresolved attempts.
decision: evaluation/9 (against): On human-time-hard tasks the needed edit grows several-fold while agents' edits stay small, so edit size does carry difficulty signal, which cuts against dismissing size.
