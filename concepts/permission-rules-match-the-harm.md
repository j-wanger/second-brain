---
name: Write permission rules over what decides the harm
aliases: [policy expressivity, permission rule granularity]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: promote-actions-the-harness-must-see, type: overlaps, why: "shared: a rule over an opaque shell string cannot see the action; differs: that one makes the action a typed tool, this one says what any permission rule must be able to name, such as paths, endpoints and argument sources"}
  - {to: untrusted-input-cannot-choose-actions, type: supports, why: "a rule that names where an argument came from is how untrusted input is kept from choosing a consequential call"}
---
Write permission rules over what decides the harm, such as the resolved path, the endpoint and method, or where an argument came from, not over a tool name or command prefix alone.

## Implementations
- notes/items/gh-google-research-camel-prompt-injection.md: a policy gate checks where each tool argument came from and denies a state-changing call whose control-flow dependencies are not public

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: policy expressivity) from unmeasured techniques filed under four ideas; no stored finding counts how often a coarse rule over-blocked or leaked, so the statement names no consequence
- 2026-11-23 b180: canary-substring-deny-leaked-by-each-route (evidence+) attached from failproofai (removal lens); statement unchanged
