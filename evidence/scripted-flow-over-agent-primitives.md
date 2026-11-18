---
status: dropped
name: One scripted session exercises every agent permission and protocol primitive
kind: technique
attached_to:
  - {to: guard-survives-runtime-change, as: technique}
---
Run one linear 24-step session against a fixture project that exercises each primitive an agent offers, such as reject, allow once, allow always, web search and parallel subagents, so different agent runtimes can be compared step by step.

## Sources
- sources/repos/slopus__happy.md: packages/dev-environments/lab-rat-todo-project/exercise-flow.md; unmeasured

## History
- 2026-11-18 b156: created from the Happy repo study
- 2026-11-18 f-b156: dropped (verifier b156, log 20824): the item is a new idea, run-each-runtime-through-one-scripted-session, not a technique under guard-survives-runtime-change, whose claim is about guards failing open; the Happy source moved there as its Implementations line
