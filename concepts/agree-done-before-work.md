---
name: Establish what done means before implementation
aliases: [sprint contract, acceptance agreed up front]
kind: process
parent: independent-verifier
theme: verification
io: {input: "a unit of work and a separate checker", operation: "establish the outcome, scope, behaviour to keep and how success is checked, from existing records where adequate", output: "an acceptance basis the result is checked against"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: completeness-query-before-work, type: overlaps, why: "shared: the test for done is fixed before work starts; differs: that one is a query for a change spread over many sites, this one the acceptance basis for the task"}
  - {to: checker-sees-intent-not-code, type: supports, why: "the acceptance basis is grounded in intent"}
---
Applied to defining done: before implementation, establish the outcome, scope, behaviour to keep and how success is checked, from existing records where adequate, then check the result against it. A written maker and checker agreement is optional.

## Implementations
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: before each sprint the generator proposes done criteria and checks, the evaluator reviews, and they iterate through files until they agree; sprint 3 had 27 criteria (unmeasured)
- notes/items/gh-fission-ai-openspec.md: OpenSpec keeps a small written layer of behaviour, agreed by human and agent before code, that stays true afterwards, against drift when requirements live only in chat (unmeasured)
- notes/items/gh-github-spec-kit.md: Spec Kit makes the agent write user stories, Given/When/Then scenarios and numbered requirements before code; no published evaluation shows spec-first improves output (unmeasured)
- notes/items/kiro-dev-docs-specs-concepts.md: Kiro's spec is a three-file chain (requirements, design, tasks) a person approves step by step, with a quick mode that skips the gates (unmeasured)
- notes/items/kiro-dev-docs-specs-concepts.md: Kiro's acceptance criteria take the EARS shape WHEN [condition/event] THE SYSTEM SHALL [expected behavior]; nothing checks that a criterion follows it (unmeasured)
- notes/items/newsletter-pragmaticengineer-com-p-building-claude-code-with-boris-cherny.md: each parallel Claude Code instance starts in plan mode, and the plan is refined until the implementation one-shots (unmeasured)
- sources/repos/Agile-V__agentic_agile_v.md: Agile-V's prompt-submit hook denies work unless a task ID resolves and a written task brief exists, so the contract precedes implementation (unmeasured)
- sources/repos/Agile-V__agile_v_skills.md: Agile V freezes requirements and acceptance criteria once proving begins; its learning loop may only propose criteria changes for a new baseline, never edit the current cycle's criteria (unmeasured)
- +4 more like these: sources/repos/asheshgoplani__agent-deck.md; sources/repos/itsallcode__openfasttrace.md; sources/repos/openai__skills.md; sources/repos/saphan-ai__proven.md
- sources/repos/asheshgoplani__agent-deck.md: a worker brief carries a gate block whose first gate, the user journey as literal keystrokes, is written and reviewed before any implementation commit; a done report without the verdict file is sent back (unmeasured)
- sources/repos/itsallcode__openfasttrace.md: a spec-first skill writes requirements, then design, then a per-issue plan, with forced stops for the user to review requirements and design before code (unmeasured)
- sources/repos/openai__skills.md: a CI-fixing skill gathers the failing checks' logs and drafts a fix plan, then implements only after the user explicitly approves it (unmeasured)
- sources/repos/saphan-ai__proven.md: coding-agent work orders give acceptance a reviewer can run (a command and its result) and scope both ways; the executor stops and says why if the order cannot be done as written (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's harness-design post; independent-verifier is the general case, this adds the contract fixed before work
- 2026-11-16 b51: dual-executable-specs-before-build (technique) attached from CodeSpec; statement unchanged
- 2026-11-16 b57: refined with OpenSpec; statement unchanged
- 2026-11-16 b57: refined with Spec Kit; statement unchanged
- 2026-11-16 b57: refined with Kiro specs docs; statement unchanged
- 2026-11-16 f-b61: Implementations line moved here from parallel-tasks-collide-in-shared-files, plan-mode half only (verifier b61, log 9402); statement unchanged
- 2026-11-16 f-fix-b59: Kiro EARS acceptance-criteria shape recorded as an Implementations line (verifier fix-b59, log 9711): f-b57 removed it from requirement-with-scenarios-grammar and no file held it; statement unchanged
- 2026-11-17 b86: refined with the Agile-V repo note; statement unchanged
- 2026-11-17 b87: refined with the Agile V skills repo note; statement unchanged
- 2026-11-17 b115: refined with the agent-deck repo study; statement unchanged
- 2026-11-17 b133: refined with the OpenFastTrace repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenAI skills catalog repo study; statement unchanged
- 2026-11-18 b154: Implementations line from the Proven repo study; statement unchanged
- 2026-11-18 f-b147: verifier b147 (log 19720): the gh-fix-ci skill approves a fix plan before implementing; it states no done criterion or check, so it is not an instance of agreeing what done means; no held idea covers plan approval before acting; openai__skills line removed; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/1 (sources/owner/2026-11-26-walkthrough-verification-1-outcome-and-done.md); reviewer-accepted wording (review/verification-1-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/1 (review/verification-1-metadata-2026-11-26.json): io.operation; io.output; relation why (to completeness-query-before-work); relation why (to checker-sees-intent-not-code)
- 2026-11-26 verification closeout: statement shortened from the reviewer-accepted draft to meet the 250-word body cap (lint), meaning kept; recorded in review/verification-closeout-reconciliation-2026-11-26.md for review
