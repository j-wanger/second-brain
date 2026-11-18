---
name: "Score skill use by expected and forbidden command patterns"
status: dropped
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Test a tool's skill text by injecting it as context, giving the agent a task prompt in one CLI call, and passing or failing on expected and forbidden command patterns, with an optional 1-5 model judge of quality.

## Sources
- sources/repos/vercel-labs__agent-browser.md: evals/README.md and evals/cases/reference-routing.ts, e.g. forbidding loading every reference with --full (unmeasured)

## History
- 2026-11-18 b162: created from the agent-browser repo study; a cheap agent-run check of skill guidance
- 2026-11-18 f-b162: dropped (verifier b162, log 21470): tool-interface-is-context already holds this repository's skill-use evals with the 1-5 judge as its notes/items/gh-vercel-labs-agent-browser.md Implementations line; exactly one outcome per item
