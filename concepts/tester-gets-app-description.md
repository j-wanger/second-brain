---
name: Give a testing agent a description of the application under test
aliases: [QA project document, tester context]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations: []
status: dropped
demoted_to: tester-gets-app-description
---
Give an agent that tests an application a short description of its features, key state and interaction surface, not only access to the running application.

## Implementations
- notes/items/arxiv-org-abs-2609-00081.md: the CAT web-app testing benchmark gives the agent a testing instruction, a QA-oriented project document (features, tech stack, key state variables, interaction surface) and a first screenshot

## History
- 2026-11-17 f-fix-b83: created (verifier fix-b83, log 12994): f-b79's store_gap said no idea covers a testing agent needing a description of the application's features, state and interaction surface, which makes the outcome new, not a drop; qa-doc-removal-dropped-bug-finding restored as its evidence+; placed in missing-information
- 2026-11-18 c: demoted to technique tester-gets-app-description on diff-only-review-misses-outside-knowledge: diff-only-review-misses-outside-knowledge decides that a checking agent gets "the intent and interface", not only the artifact; this applies it to a testing agent ("a short description of its features, key state and interaction surface, not only access to the running application").
