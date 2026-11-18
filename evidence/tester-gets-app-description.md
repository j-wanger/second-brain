---
name: "Give a testing agent a description of the application under test"
kind: technique
attached_to:
  - {to: diff-only-review-misses-outside-knowledge, as: technique}
---
Give an agent that tests an application a short description of its features, key state and interaction surface, not only access to the running application.

## Sources
- notes/items/arxiv-org-abs-2609-00081.md: the CAT web-app testing benchmark gives the agent a testing instruction, a QA-oriented project document (features, tech stack, key state variables, interaction surface) and a first screenshot

## History
- 2026-11-18 c: demoted from idea tester-gets-app-description: diff-only-review-misses-outside-knowledge decides that a checking agent gets "the intent and interface", not only the artifact; this applies it to a testing agent ("a short description of its features, key state and interaction surface, not only access to the running application").
