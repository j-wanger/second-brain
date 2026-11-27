---
name: Make processes an agent operates accessible to it
aliases: [all in code, process as code]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: deterministic-baseline-first, type: supports, why: "a process kept as code is one code can run and check without the model"}
---
Make a process an agent should operate accessible and understandable through a suitable interface: files and code often help, and a supported application or wiki can serve. Reading a process grants no permission to change it.

## Implementations
- sources/repos/alibaba__open-code-review.md: CI is YAML, review rules JSON, release Makefile and shell, issue and PR templates markdown; argued as what lets the agent take over more of the work (unmeasured)

## History
- 2026-11-17 b112: created from the open-code-review repo study
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/5 (sources/owner/2026-11-26-walkthrough-harness-engineering-5-tool-choices.md); reviewer-accepted wording (review/harness-engineering-5-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
