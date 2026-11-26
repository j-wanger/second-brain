---
id: harness-engineering/5
theme: harness-engineering
question: What tool surface does the agent get?
principle: Offer a few task-shaped tools, and make any action the harness must gate, render, audit or parallelize a typed tool rather than a shell string.
check: 'List the agent''s tools and, separately, every action the harness gates, audits or renders. PASS: tools map to agent tasks with no near-duplicate pair, each gated, audited or irreversible action is its own typed tool, and any shell runs inside a fixed boundary. PARTIAL: a gated action is enforced only by matching shell command text. GAP: an irreversible action is reachable only as a shell string, or a shell with network reach sits beside untrusted input and private data.'
status: proposed
ideas:
- consolidate-tools-by-task
- promote-actions-the-harness-must-see
- agent-writes-programs-over-tools
- write-tools-during-the-task
- tool-exposure-timing
loose:
- extension-placement-sets-its-reach
- keep-agent-operated-processes-as-code
from:
- harness-engineering/5
audit: passes
---
**Default:** Offer a few task-shaped tools, and make any action the harness must gate, render, audit or parallelize a typed tool rather than a shell string. A shell for breadth is added only when [decision: "What can the agent reach without asking?"] finds the task needs it, inside the boundary of [decision: "How is the agent contained during a run instead of approving each action?"], and [decision: "How is untrusted input kept from steering consequential actions?"] takes precedence where untrusted input, private data and outbound sending meet. Every irreversible action is a typed tool behind [decision: "Which actions still get a per-action gate?"]. Scripting over tools or writing tools at runtime is on only for models measured to benefit.
**Why:** Overlapping tools distract, and autonomous scaffolds with 0 to 37 tools all covered the same four capabilities (read, search, edit, execute). An opaque shell string gives the harness no action-specific hook to gate or audit.
**Changes when:** The model is weak: a 100-tool menu, runtime tool-writing and tool-making nudges hurt weak models but not strong ones, so consolidate harder and keep code-mode off; code-mode also batched only for agents already issuing parallel calls and raised output tokens on large edits. Never cut below the tools the task uses; a tool that hurts from step one can help after repeated failures, so expose it then.

## Open
- Conflict (agent-boundaries/4 vs harness-engineering/5): To deny 'git add -A && git commit' as one call, the set-first rule has to match chained shell command text, since commit is not a typed tool in a shell-for-breadth agent. harness-engineering/5 grades 'a gated action is enforced only by matching shell command text' as PARTIAL, so enforcing agent-boundaries/4's rule as written lowers harness-engineering/5's grade unless sweep-and-commit becomes a typed tool, which neither decision requires. Resolved 2026-11-25 on agent-boundaries/4's side (owner walkthrough, sources/owner/2026-11-25-walkthrough-agent-boundaries-4-per-action-gates.md): agent-boundaries/4 no longer requires a blanket ban on chaining; its rule is functional (act only on the inspected target set) and does not claim that matching shell text is adequate enforcement. This is a reciprocal correction of a stale note only: harness-engineering/5's principle, Default, check, status and audit are unchanged, and it is neither adopted by the owner nor re-audited here.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
