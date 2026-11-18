---
name: Score over all planned instances, with a strict variant beside
aliases: [missing answer scores zero]
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
The denominator is all planned instances, so a missing answer scores zero. Infrastructure drops leave the denominator but are disclosed, a strict variant counting them as misses is reported beside, and nondeterministic mutants are removed before scoring.

## Sources
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench score.py and docs/metrics.md
- notes/items/gh-swe-bench-swe-bench.md: an advisory, read-only infra classifier labels logs post hoc and never changes the score denominator
- notes/items/gh-codeintegrity-ai-mutahunter.md: Mutahunter drops timeouts and crashes from the score as unexpected, so its denominator moves with test-runner noise (the case to avoid)
- notes/items/artificialanalysis-ai-agents-coding-agents.md: three attempts per task, averaged per task then across tasks; errors, timeouts and safety blocks score zero, while missing telemetry is left out of averages
- sources/repos/SWE-bench__SWE-bench.md: infra_failure.py is advisory; a flagged instance stays in the unresolved and error lists, so the denominator is unchanged
- sources/repos/ag2ai__Agents_Failure_Attribution.md: evaluate.py divides exact matches by all labelled files; unparsed predictions count wrong
- sources/repos/google-research__rrsi.md: evaluate.py scores a crashed, timed-out or missing trial 0 with the full denominator, so breaking hard tasks cannot raise a score; over 0.2 missing makes the evaluation invalid
- sources/repos/langchain-ai__deepagents.md: aggregate_shards.py divides capped passes by tasks x rollouts, so missing rollouts count as failures and duplicates cannot inflate a task

## History
- 2026-11-16 b9: created from Req2Test-Bench
- 2026-11-16 b23: Sources line from the SWE-bench harness; statement unchanged
- 2026-11-17 b70: Sources line added, from Mutahunter
- 2026-11-17 b83: Sources line added from the Artificial Analysis index
- 2026-11-17 b104: Sources line from the SWE-bench repo study; statement unchanged
- 2026-11-17 b110: Sources line from the Who&When repo study
- 2026-11-17 b110: Sources line from the Who&When Pro repo study
- 2026-11-17 f-b110: Who&When Pro Sources line removed (verifier b110, log 15674): a source that silently drops errored traces contradicts this statement; moved to preregister-runs-keep-failures as the case to avoid
- 2026-11-17 b129: Sources line from the RRSI repo study; statement unchanged
- 2026-11-18 b137: Sources line from the deepagents repo study
