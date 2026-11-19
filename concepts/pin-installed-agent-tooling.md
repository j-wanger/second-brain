---
name: Install agent tooling pinned, with a date cutoff and no install scripts
aliases: [agent tooling supply chain, forged extension, pinned agent install]
kind: pattern
parent: null
theme: agent-boundaries
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: lethal-trifecta, type: contrasts, why: "that one is attacker text steering a sound agent; this one is attacker code shipped as the agent tooling itself, which no input defence sees"}
  - {to: agent-inherits-ambient-capabilities, type: supports, why: "tooling that runs on load acts with every capability the user's environment holds"}
---
Agent tooling from a registry or marketplace runs with the user's access on load. Pin it to an exact version with a publish-date cutoff and install scripts off (protection inferred from one incident); a vendor badge is not a signature.

## Implementations
- notes/items/phorion-io-blog-offical-claude-code-vsx-compromise.md: several readers took a "Made by" vendor badge on a third-party marketplace as proof of signing that did not exist (unmeasured)

## History
- 2026-11-17 b85: created from the Phorion advisory on a forged coding-agent editor extension; no idea covered the agent's own tooling as a supply-chain path (install-without-lifecycle-scripts and the incident findings hung off lethal-trifecta and guard-the-boundary-out-of-reach); placed under untrusted-input-steers-the-agent, the closest hub
- 2026-11-17 f-b85: statement hedged (verifier b85, log 12895): that pinning would have stopped the forged builds is the note's inference from one incident
