---
name: Measure how people oversee agents in deployment, not only before it
aliases: [field baseline for autonomy, deployed-traffic measurement]
kind: process
parent: null
theme: evaluation
io: {input: sampled deployed agent traffic, operation: "label each item into a fixed form with a model validated on human-graded samples, count mechanical signals with plain telemetry, aggregate by cluster", output: a field baseline of autonomy, oversight and risk}
hubs:
  - {hub: misleading-scores, role: primary}
  - {hub: agent-oversteps-its-limits, role: also}
relations:
  - {to: check-the-scoring-instrument, type: supports, why: "the field rates are only as good as the labeller that produced them, so it is validated against human grades"}
  - {to: fixed-boundary-over-approvals, type: supports, why: "field data shows how approval habits shift with experience"}
  - {to: close-the-production-loop, type: overlaps, why: "shared: signals come from real use, counted by code rather than by someone's recall; differs: this builds a baseline of how people oversee agents, that turns failure signals into notes and trials"}
---
Pre-deployment evals do not show how much autonomy people actually give agents or how they oversee them. Measure that from sampled deployed traffic, with model labels checked against human grades and plain telemetry wherever code can count.

## Implementations
- notes/items/anthropic-com-research-measuring-agent-autonomy.md: about 998k sampled API tool calls and 500k coding-agent sessions labelled into a fixed form, clustered, and checked against staff-graded samples; turn duration, auto-approve and interruption rates come from telemetry
- sources/repos/Arize-ai__phoenix.md: tools emit an approval marker and a deterministic code evaluator scores each manual accept or reject per tool span, excluding automatic accepts (unmeasured)
- sources/repos/FailproofAI__failproofai.md: messages people type to agents are scored for correcting, frustrated or doubtful signals and flagged at 35 of 100; scheduled, injected, sub-agent and scripted prompts are not scored (unmeasured)
- sources/repos/SALT-NLP__SWE-chat.md: labels each real session by the agent-authored share of committed code, computed from commits: 0% human-only, 99% or more agent-only, otherwise collaborative
- sources/repos/Aider-AI__aider.md: counts each release's new source-code lines by git blame, crediting the agent when a commit subject starts 'aider:' or carries a co-authored-by aider trailer; docs and prompt files excluded (unmeasured)
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: a reliability guide says to measure approval, correctness and human modification separately per action type and widen autonomy only by explicit transfer-of-control decisions backed by that record (unmeasured)

## History
- 2026-11-17 b76: created from Anthropic's Measuring AI agent autonomy in practice; no idea covered field measurement of oversight
- 2026-11-17 b88: refined with the Phoenix repo; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the failproofai repo study
- 2026-11-17 b103: refined with the SWE-chat repo study; statement unchanged
- 2026-11-19 b175: overlaps relation to close-the-production-loop added, the other side of the new idea's overlap; statement unchanged
- 2026-11-23 b181: refined with the aider repo study (release authorship share from git attribution); statement unchanged
- 2026-11-24 b182: refined with the engineering-reliable-coding-agents repo study; statement unchanged
