---
name: "Grow the agent's verification harness from its asks, judged by need"
aliases: [ask the agent what it needs, incremental harness, harness by request]
kind: process
parent: null
theme: improving-the-harness
io: {"input": "real agent sessions and escaped bugs", "operation": "ask the agent what it lacks to check its work and check what already exists; build, adapt, defer or decline each ask, or an escape's missing check, by need and expected value", "output": "tools, context and rules the agent uses to verify its own changes"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: "error-analysis-before-evaluators", type: "overlaps", why: "shared: build checks from real failures and work, with requirement-based preventive cases allowed; differs: this one also asks the agent itself what it lacked to check its work"}
  - {to: independent-verifier, type: borrows_from, why: "the rules part of the harness is a grader the agent does not control"}
  - {to: write-tools-during-the-task, type: overlaps, why: "shared: tools are built as needs appear rather than up front; differs: here people decide on what the agent asks for and what they build persists, there the agent writes its own tools inside one task and they are discarded"}
---
Grow the harness an agent checks its work with (tools, context, rules) from real needs: ask the agent what it lacked, checking what already exists, then build, adapt, defer or decline each request by need and value.

## Implementations
- notes/items/heal-dev-verification-harness.md: engineers asked the coding agent in most sessions what it needed to test its code; ten of fifteen asks over about four weeks were built, from seed data to injected-bug beds (unmeasured)
- notes/items/heal-dev-verification-harness.md: the harness has three parts: tools (tests, the app on seed data, vendor stand-ins), context (how to boot, what was verified) and rules, chiefly a grader the agent does not control
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: start with a minimal system prompt on the best model and add instructions and examples only for observed failures (guidance, no evaluation)
- notes/items/gh-garrytan-gbrain.md: the agent logs a one-line friction record when a command, doc or next step confuses it, and a test harness collects these (unmeasured)
- notes/items/openai-com-index-harness-engineering.md: with agents writing all the code, human attention was the scarce resource, and early progress was slow because the environment was underspecified (self-reported)
- notes/items/peterp-me-articles-personal-software-factories-are-a-waste-of-time.md: a commenter says the factory should emerge from repeated steps, not come first (opinion, unmeasured)
- sources/repos/THU-Agent__continual-harness-evolution.md: a harness spec says start minimal and add components only when needed (unmeasured)
- sources/repos/Tencent__SkillHone.md: an agent hitting a reproducible skill defect must stop and file an issue with a regression test (unmeasured)
- sources/repos/arisvas4__codified-context-infrastructure.md: context docs are written when an agent makes a mistake or a context search comes back empty, and a specialist agent is added when a domain keeps failing the same way (unmeasured)

## History
- 2026-11-16 b48: created from Heal's verification-harness post; no idea held that a harness is grown from the agent's own asks
- 2026-11-16 b58: refined with Anthropic's context engineering post; statement unchanged
- 2026-11-16 f-b54: overlaps relation to write-tools-during-the-task added, the reverse side of the b54 partial (verifier b54, log 8072); statement unchanged
- 2026-11-16 b60: refined with gbrain's friction log; statement unchanged
- 2026-11-16 b61: refined with OpenAI's harness engineering post; statement unchanged
- 2026-11-17 b75: requested-tool-table-raised-pass-rate and read-only-tool-builder-on-request attached from CoAgent; statement unchanged
- 2026-11-17 b83: refined with the personal-software-factories post; statement unchanged
- 2026-11-17 b106: refined with the continual-harness-evolution repo; statement unchanged
- 2026-11-17 b106: refined with the SkillHone repo study; statement unchanged
- 2026-11-17 b115: refined with the Codified Context companion repo; statement unchanged
- 2026-11-18 b146: refined with the Open-Inspect repo study; statement unchanged
- 2026-11-18 f-b146: open-inspect__background-agents line removed (verifier b146, log 19596): the source states the opposite stance (give the agent everything up front), with no asks and no incremental building; no idea holds 'prove work with an engineer's tools'
- 2026-11-27 evaluation closeout: relation why (to error-analysis-before-evaluators) revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md); io.operation revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-metadata-2026-11-27.json); relation why (to write-tools-during-the-task) revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
