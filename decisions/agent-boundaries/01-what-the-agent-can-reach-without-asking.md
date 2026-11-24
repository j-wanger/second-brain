---
id: agent-boundaries/1
theme: agent-boundaries
question: What the agent can reach without asking
status: proposed
ideas:
- agent-inherits-ambient-capabilities
- agent-reads-with-askers-access
- keep-private-values-out-of-context
- model-traffic-intermediary-is-a-party
---
**Default:** inventory what the agent inherits before drawing the boundary. Child processes inherit capabilities, not just secrets: an agent socket or stored login lets them act as the user with no value in view, so remove unneeded routes and do not let a daemon carry them across sessions [[agent-inherits-ambient-capabilities]]. Keep private values out of context; the owner inspects them and guards print fixed messages [[keep-private-values-out-of-context]]. An agent serving several people reads with the asker's access [[agent-reads-with-askers-access]]. Any intermediary with plaintext model traffic is a party, not transport [[model-traffic-intermediary-is-a-party]].
**Why:** a value in context surfaces in tool calls with no attacker involved [[agent-email-leaks]], and a login token can carry far wider scopes than inference [[login-token-wider-than-inference]].
**Changes when:** a value must be in reach: then cut the agent's way out instead, since such a value leaks through tool calls with no attacker [[lethal-trifecta]]. Redaction is not a substitute; it leaked most labelled values [[seeded-redaction-missed-most-labels]].

## History
- 2026-11-23: extracted verbatim from themes/agent-boundaries.md section 1; ideas placed by the principles dry run (review/principles/)
