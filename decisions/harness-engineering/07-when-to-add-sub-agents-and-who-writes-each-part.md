---
id: harness-engineering/7
theme: harness-engineering
question: When to add sub-agents, and who writes each part?
principle: Split work across agents only where it separates, and let exactly one agent write each part; other agents contribute review, answers or gathered results, not edits.
check: 'List each sub-agent the harness can spawn with its stated purpose, and each file or record set agents write. PASS: each sub-agent maps to one named separable kind; every file or record set has exactly one writing agent, and reviewers, answerers and gatherers have no write access to it. PARTIAL: a sub-agent has no named kind, or two agents write one part under a lock. GAP: small bounded tasks fan out by default, or several agents edit one part with no owner.'
status: proposed
ideas:
- fan-out-only-for-separable-work
- single-writer-agents
- same-model-swarms-fail-together
loose: []
from:
- harness-engineering/8
- harness-engineering/9
audit: passes
---
**Default:** Split work across agents only where it separates, and let exactly one agent write each part; other agents contribute review, answers or gathered results, not edits. Separation means large reads the caller does not need, complementary parts with clear owners, alternative attempts with a selector, independent checking, or measured tool confusion; copies of one model tend to fail together, so they add less independence than their count. A gatherer's return is shaped under [decision: "How is tool and command output shaped before the model reads it?"], keeping blockers; a checker's input follows [decision: "Who checks the work, and what are they given?"]; what an agent taking over a part receives follows [decision: "What does an agent continuing another's work receive?"].
**Why:** On small bounded tasks fan-out raised cost and lowered success, and parallel writers on one task conflict because each action carries unstated choices: two subagents splitting a build made mismatched style choices even with the task copied to each, and in one benchmark a second peer agent cost more than it added.
**Changes when:** Very long decomposable builds: sixteen parallel writers with lock files and standing roles built a compiler (yet overwrote each other on one shared bug), and sub-agents gained only on the longest tasks; then several writers may run, each in its own working copy per [decision: "How do agents running at once on separate tasks avoid conflicting?"]. Small codebases: savings from delegated reads grow with repo size and exploration time, so a small repo leaves little to delegate.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
