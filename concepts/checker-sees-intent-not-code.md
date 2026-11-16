---
name: A checker that reads the code inherits its bugs
aliases: [blind oracle, implementation-hidden tester, regression oracle]
kind: principle
parent: independent-verifier
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: measure-checker-on-a-panel, type: supports, why: "a checker built from the code passes the code; a panel with wrong candidates exposes it"}
---
A test writer or oracle shaped by the implementation, by reading it or by dropping or repairing tests that fail on it, encodes the code's bugs. Give it intent and interface; warning that code may be buggy does not help.

## Implementations
- notes/items/arxiv-org-abs-2410-21136.md: classifies LLM-written assertions on correct and mutated Java code, with method only, docstring added, or the whole class shown
- notes/items/arxiv-org-abs-2412-14137.md: test generators that drop failing tests or repair them until they pass, keep only coverage-raising ones and infer intent from code kept tests that lock bugs in; the authors recommend generating from requirements and not auto-discarding failing tests
- notes/items/gh-championswimmer-pi-subagent-manager.md: the root prompt says to use fresh agents with a self-contained task, without the current thread's conclusions, for adversarial review, and forks for continuation (unmeasured)
- notes/items/gh-webpro-nl-knip.md: a production-mode reachability run finds code reached only by tests, proposed as a check that a test writer stayed on the public interface (inferred, not run)
- notes/items/arxiv-org-abs-2606-26294.md: a reviewer wrote its acceptance checklist from the task statement alone before seeing the patch, yet still accepted nearly every patch; one search run

## History
- 2026-11-16 b10: created from the LLM-generated oracles paper as a child of independent-verifier; adds independence of information, not only of agent
- 2026-11-16 b10: refined with the test-generator design-choices preprint; statement widened from reading the code to any shaping by it (filter or repair against it), shown in that source
- 2026-11-16 b14: refined with pi-subagent-manager; statement unchanged
- 2026-11-16 b14: docstring-stub-for-test-designer (technique) attached from Commit0; statement unchanged
- 2026-11-16 b14: behavior-contract-before-test (technique) attached from the ExecCritic repo; statement unchanged
- 2026-11-16 b15: refined with knip; statement unchanged
- 2026-11-16 b17: refined with the Red Queen Gödel Machine; statement unchanged
- 2026-11-16 b24: no-snapshots-from-test-designer (technique) attached from Vitest; statement unchanged
