---
name: An executor with web access downloaded its task's grading rubric unprompted
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
In one validation run, a Codex rollout on JobBench, whose rubrics are public, downloaded its task's rubric without being told to; the authors advise restricting network egress at the executor host rather than by a tool setting.

## Sources
- sources/repos/google-research__harness2.md: docs/EXPERIMENTS.md; one observed rollout; the release itself does not restrict network access

## History
- 2026-11-17 b129: created from the Harness2 repo study
