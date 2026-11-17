---
name: Maker and checker agree what done means before work starts
aliases: [sprint contract, acceptance agreed up front]
kind: process
parent: independent-verifier
io: {input: "a unit of work and a separate checker", operation: "the maker proposes done criteria and how each is checked; the checker reviews until both agree in writing", output: "an agreed contract the checker grades against"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: completeness-query-before-work, type: overlaps, why: "shared: the test for done is fixed before work starts; differs: that one is a query for a change spread over many sites, this one a negotiated contract between two roles"}
  - {to: checker-sees-intent-not-code, type: supports, why: "the contract is written from intent before any code exists"}
---
Applied to defining done: before work starts, the maker proposes what done means and how it will be checked, and the checker reviews it until both agree in writing. The checker then grades against that agreement.

## Implementations
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: before each sprint the generator proposes done criteria and checks, the evaluator reviews, and they iterate through files until they agree; sprint 3 had 27 criteria (unmeasured)
- notes/items/gh-fission-ai-openspec.md: OpenSpec keeps a small written layer of behaviour, agreed by human and agent before code, that stays true afterwards, against drift when requirements live only in chat (unmeasured)
- notes/items/gh-github-spec-kit.md: Spec Kit makes the agent write user stories, Given/When/Then scenarios and numbered requirements before code; no published evaluation shows spec-first improves output (unmeasured)
- notes/items/kiro-dev-docs-specs-concepts.md: Kiro's spec is a three-file chain (requirements, design, tasks) a person approves step by step, with a quick mode that skips the gates (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's harness-design post; independent-verifier is the general case, this adds the contract fixed before work
- 2026-11-16 b51: dual-executable-specs-before-build (technique) attached from CodeSpec; statement unchanged
- 2026-11-16 b57: refined with OpenSpec; statement unchanged
- 2026-11-16 b57: refined with Spec Kit; statement unchanged
- 2026-11-16 b57: refined with Kiro specs docs; statement unchanged
