---
name: A process an agent should run must live as code
aliases: [all in code, process as code]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: deterministic-baseline-first, type: supports, why: "a process kept as code is one code can run and check without the model"}
---
Keep every process an agent should operate as files it can read and change, such as CI config, rules, release scripts and templates. A process held in a GUI, a wiki or someone's head is one the agent cannot operate.

## Implementations
- sources/repos/alibaba__open-code-review.md: CI is YAML, review rules JSON, release Makefile and shell, issue and PR templates markdown; argued as what lets the agent take over more of the work (unmeasured)

## History
- 2026-11-17 b112: created from the open-code-review repo study
