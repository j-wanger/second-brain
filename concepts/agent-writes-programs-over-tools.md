---
name: Let the agent script its tool calls when it helps
aliases: [code as action, tool combinators, model out of the hot loop]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: tool-interface-is-context, type: overlaps, why: "shared: how tools are offered shapes how the agent uses them; differs: this one lets the agent combine calls in a program or batch when that helps"}
---
Let an agent combine tool calls in a small program or batch when that improves the work, respecting dependencies and required inspection or authorization, keeping limits and stops effective, and preserving each call's failure or unknown outcome.

## Implementations
- sources/repos/BoundaryML__baml.md: proposes giving the agent combinators over tools (sequence, forEach, bind) so it emits a small program per turn instead of one call per loop iteration (unmeasured)
- sources/repos/QoderAI__better-harness.md: moving a tool from MCP to a CLI or code mode changes context and orchestration, not privilege; authorization, audit and confirmations stay, and data kept out of context leaves a reviewable receipt (unmeasured)
- sources/repos/badlogic__pi-skills.md: the browser skill tells the agent to batch several clicks into one evaluated script instead of one call each, and to read page state from the DOM rather than screenshots (unmeasured)
- bound: sources/repos/hyang0129__onlycodes.md: a design review estimated one failed one-shot script at about 2,400 tokens against 1,700 for sequential calls, so scripts win only above about 70% first-attempt success (estimate, unmeasured)
- sources/repos/langfuse__langfuse.md: a CI agent prompt says every denied call still costs a full model turn and forbids todo-list tools, since each such call is a turn that produces nothing (unmeasured)
- bound: sources/repos/openai__openai-agents-python.md: approval-sensitive or high-impact tools are better kept as direct calls, so a person reviews each action before it becomes part of a larger program (unmeasured)
- sources/repos/stanfordnlp__dspy.md: tools enter the sandbox as Python source, called as code, not JSON (unmeasured)

## History
- 2026-11-17 f-b90: created (verifier b90, log 13358): b90's own store_gap said no idea states code-as-action, which makes the outcome new, not an Implementations line on tool-interface-is-context; the BAML line moved here
- 2026-11-17 b103: refined with the better-harness repo study; statement unchanged
- 2026-11-17 b115: refined with the pi-skills repo study; statement unchanged
- 2026-11-17 b125: per-kind-host-call-budgets and shared-output-budget-across-batch (technique) attached from the fallow repo study; statement unchanged
- 2026-11-17 b131: bound line and six findings from the onlycodes repo study (cost sign flips by cell, failure cost, edit friction, output tail, pilot, batching); statement unchanged, as it prescribes the pattern without claiming a saving
- 2026-11-18 b138: Implementations line from the langfuse repo study; statement unchanged
- 2026-11-18 b146: refined with the OpenAI Agents SDK repo study; statement unchanged
- 2026-11-18 b157: refined with the DSPy repo study; statement unchanged
- 2026-11-18 f-b138: langfuse__langfuse line removed (verifier b138, log 18855): the source demands one command per Bash call, which points away from combining calls in one program
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to tool-interface-is-context)
- 2026-11-26 p: owner accepted proposal agent-writes-programs-over-tools@he-walkthrough-2026-11-26; statement replaced
- 2026-11-26 harness-engineering closeout: name replaced with the reviewer-accepted display name (review/harness-engineering-5-idea-rewordings-2026-11-26.md) after the signed rewording was accepted and pulled (33b07141)
