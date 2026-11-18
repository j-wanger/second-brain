---
name: Judge a triage spec against a golden spec from the merged human fix
kind: technique
attached_to:
  - {to: judge-criteria-over-judge-model, as: technique}
---
Build a triage eval from merged human pull requests: a model writes a golden spec from the issue and diff, pruning secondary refactor files; a judge without codebase access scores the candidate against it on 4 criteria, 0 to 2.

## Sources
- sources/repos/google-gemini__gemini-cli.md: caretaker-agent evals/triage generate_golden_spec.md and judge.md, plus a binary human-PR match; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
