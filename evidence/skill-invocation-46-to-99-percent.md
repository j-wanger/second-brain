---
name: Agents invoked their given skills 46% to 99% of the time
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence-}
---
Across model and harness configurations, agents given task skills invoked them in 46% to 99% of runs, and some failed runs did invoke the skill.

## Sources
- sources/repos/benchflow-ai__skillsbench.md: v1.1 news post; counts task-specific skills only and depends on the harness exposing skill use

## History
- 2026-11-17 b116: created from the SkillsBench repo note
- 2026-11-17 f-b116: evidence+ changed to evidence- on small-always-loaded-layer (verifier b116: agents skipping given skills in up to 54% of runs is the fetch condition failing)
- 2026-11-19 b169: moved from keep-loaded-context-small to separate-retrieval-from-use (consolidation): invocation varied 46-99% and some failed runs did invoke: found vs used
- 2026-11-19 f-b169: verifier b169 (log 22763): restored to keep-loaded-context-small (evidence-), kept on separate-retrieval-from-use: skipped on-request skills are the absorbed fetch condition failing
