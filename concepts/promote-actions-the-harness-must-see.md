---
name: Control consequential actions through every route
aliases: [bash first, dedicated tool for gating]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: agent-misuses-its-tools, role: also}
relations:
  - {to: tool-interface-is-context, type: overlaps, why: "shared: how an action is offered as a tool is a design choice; differs: that one shapes the tool for the agent, this one for what the harness can intercept"}
  - {to: guard-the-boundary-out-of-reach, type: supports, why: "a guard must see the actual action and target; an opaque shell string alone does not show them, so that route needs its own control"}
---
A shell gives breadth but an opaque command string. Check and control consequential actions and their actual targets outside the model through every route; a typed tool is one way, a properly controlled command line another.

## Implementations
- sources/repos/anthropics__skills.md: agent-design.md: a dedicated tool gives the harness an action-specific hook with typed arguments it can intercept, gate, render or audit; rule of thumb, start with bash for breadth (unmeasured)
- sources/repos/itsallcode__openfasttrace.md: no tool server by design: agents drive the CLI with skills, since models write the input format and read the reports without trouble (unmeasured)
- sources/repos/jeduden__mdsmith.md: skills tell the agent to run each command as its own shell call with no chaining, variable prefixes or captures, because the tool allowlist matches only the command's leading text (unmeasured)
- sources/repos/nanocoai__nanoclaw.md: system actions such as scheduling a task go out as structured rows, not natural language, and the host validates permissions, executes them and writes the result back (unmeasured)

## History
- 2026-11-17 b114: created from the anthropics/skills repo study; no idea covered when to move an action out of a general shell tool
- 2026-11-17 b133: refined with the OpenFastTrace repo study; statement unchanged
- 2026-11-17 b133: refined with the mdsmith repo study; statement unchanged
- 2026-11-18 b143: refined with the nanoclaw repo study; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/5 (sources/owner/2026-11-26-walkthrough-harness-engineering-5-tool-choices.md); reviewer-accepted wording (review/harness-engineering-5-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to guard-the-boundary-out-of-reach)
