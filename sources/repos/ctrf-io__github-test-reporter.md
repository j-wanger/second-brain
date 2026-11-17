---
repo: ctrf-io__github-test-reporter
url: https://github.com/ctrf-io/github-test-reporter
commit: aaf2cb9dd8a018579e0ba4e5340a84875b62940d
studied: 2026-11-16
files_read: [README.md, docs/build-your-own-report.md, src/integrations/ai.ts]
---
A GitHub Action that renders CTRF-format test results into job summaries, PR comments and checks via Handlebars templates, with flaky/fail-rate insights across runs and an optional LLM summary of failed tests.

## Nothing general

The only agent-adjacent feature, the AI failed-test summary, is a thin dispatch to the external `ai-ctrf` package (prompts and context assembly live there, not here); the rest is CI test reporting with no agent or context-engineering angle.
