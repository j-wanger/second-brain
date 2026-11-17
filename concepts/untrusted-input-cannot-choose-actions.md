---
name: Once untrusted input is read, it cannot choose consequential actions
aliases: [injection safety by construction, design patterns against prompt injection]
kind: principle
parent: null
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: lethal-trifecta, type: overlaps, why: "shared: models cannot separate instructions from data, so design rather than detection must hold; differs: that one removes a leg to stop leaks, this one constrains what read input can trigger, covering any harmful action"}
  - {to: test-defenses-against-adaptive-attackers, type: supports, why: "a design that holds when the model is fooled does not depend on detection rates"}
---
Defend against injection by construction, not detection: after an agent has read untrusted input, constrain it so that input cannot trigger any consequential action. This costs utility, which favours narrow agents with clear trust boundaries.

## Implementations
- notes/items/arxiv-org-abs-2506-08837.md: six patterns (action-selector, plan-then-execute, LLM map-reduce, dual LLM, code-then-execute, context-minimization) each limit what a model call sees and what its output can influence
- notes/items/arxiv-org-abs-2506-08837.md: the authors argue for application-specific agents with clear trust boundaries over general ones, since safe designs cost utility (unmeasured)
- notes/items/arxiv-org-abs-2503-18813.md: CaMeL: untrusted data never changes control flow, and a policy engine checks every side-effecting tool call against data provenance, denying by default with a reason; its README says the interpreter likely contains bugs

## History
- 2026-11-16 b55: created from the design-patterns paper note; lethal-trifecta covers leaks only (its own bound), and no idea stated the by-construction rule for any consequential action
- 2026-11-17 b71: refined with CaMeL; statement unchanged; camel-utility-cost attached
- notes/items/gh-google-research-camel-prompt-injection.md: CaMeL: a trusted model writes the whole plan as code from the user request alone, untrusted data moves only as values, and each tool call is checked against argument provenance
- bound: notes/items/gh-google-research-camel-prompt-injection.md: provenance tracked inside an interpreter does not follow data through files, so for coding agents running arbitrary shell commands it is no security boundary; isolation stays at the container (reasoned, untested)

## History
- 2026-11-16 b55: created from the design-patterns paper note; lethal-trifecta covers leaks only (its own bound), and no idea stated the by-construction rule for any consequential action
- 2026-11-17 b72: refined with CaMeL; provenance-guarantee-cost-seven-points (evidence+), value-provenance-capabilities, argument-provenance-policy-gate and redact-tainted-error-feedback (technique) attached; statement unchanged
- 2026-11-17 b72: bound from CaMeL; statement unchanged
