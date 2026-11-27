---
name: Point the agent at what its workspace already holds
aliases: [fixture-grounded setup, reuse project assets, own prior work as context]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: tests-own-their-data, type: contrasts, why: "this reuses declared project fixtures; that one warns against a shared mutable world other changes alter"}
  - {to: abstain-when-unsupported, type: contrasts, why: "that idea covers information never given; here the information is present and the agent guesses instead of using it"}
  - {to: "separate-retrieval-from-use", type: "supports", why: "information sitting in the workspace shows it was available, not that it was delivered, used or helped; pointing the agent there may improve access, without settling the diagnosis or the fix"}
---
When what an agent needs already sits in its workspace, such as project fixtures, helpers or its own earlier verified work, tell it to build on those. Left alone, it copies precedent in files it edits, seldom from elsewhere.

## Implementations
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench: one prompt paragraph to set up every precondition through the project's fixtures, helpers and entry points; and the agent's own passing tests for smaller prerequisite requirements handed to a retry
- notes/items/arxiv-org-abs-2510-12702.md: NL2Contract adds signatures and docstrings of called functions and surrounding definitions, saying models otherwise invent non-existing code (not ablated)
- notes/items/arxiv-org-abs-2603-17104.md: SLUMP: the agent builds the right module mid-session, then the final pipeline bypasses it and reimplements a simpler version (the case to avoid)
- notes/items/builders-ramp-com-post-why-we-built-our-background-agent.md: the agent reads its own harness's source to learn how it behaves rather than guess (unmeasured)
- notes/items/arxiv-org-abs-2607-03316.md: give a reviewer open issues and the known-bug file so it stops raising redundant and out-of-scope findings (inferred, untested)
- notes/items/arxiv-org-abs-2510-18270.md: TestPrune hands the agent existing tests as usage examples, since models edit a test better than they write one (unmeasured)
- notes/items/arxiv-org-abs-2609-36730.md: LibraryDesignBench: agents building on other agents' code tend to rewrite what exists, so codebases grow; the benchmark asks whether a designed library gets reused
- notes/items/simonwillison-net-guides-agentic-engineering-patterns.md: open each session on an existing project with the exact test command, claimed to show the agent the suite exists, its size, and to make it add tests (unmeasured)
- +7 more like these: notes/items/arxiv-org-abs-2603-17104.md; notes/items/gh-fission-ai-openspec.md; notes/items/gh-anthropics-claude-code-security-review.md; notes/items/gh-aider-ai-aider.md; notes/items/gh-zju-aces-ise-chatunitest.md; sources/repos/LLM4SoftwareTesting__TestEval.md; sources/repos/pnpm__pnpm.md
- notes/items/arxiv-org-abs-2603-17104.md: a review check asks whether the final entry point imports the modules the work added (unmeasured)
- notes/items/gh-fission-ai-openspec.md: before writing a new spec, the agent lists existing capabilities, reads their requirements and reuses existing capability paths rather than inventing near-duplicates (instruction, unmeasured)
- notes/items/gh-anthropics-claude-code-security-review.md: security reviewer prompt: research the repo's existing security patterns, compare the new code with them, then assess (unmeasured)
- notes/items/gh-aider-ai-aider.md: aider sends a ranked signature map of code outside the open files so the agent reuses existing functions instead of inventing duplicates (stated purpose, no ablation)
- notes/items/gh-zju-aces-ise-chatunitest.md: the test-generation prompt carries existing call sites of the focal method beside its source and dependency signatures (unmeasured)
- sources/repos/LLM4SoftwareTesting__TestEval.md: for N diverse tests, one conversation appends each generated test and asks for the next to differ and cover other statements and branches, instead of N independent samples (unmeasured)
- sources/repos/pnpm__pnpm.md: before implementing, the agent checks whether existing capabilities already solve the request and extends the owning feature instead of adding a parallel one (unmeasured)

## History
- 2026-11-16 b9: created from Req2Test-Bench; no existing idea prescribes using information already in reach (abstain-when-unsupported covers information never given); fixture-grounded-setup, workspace-held-missing-information and own-prior-tests-raise-retry attached
- 2026-11-16 b11: contrasts relation to tests-own-their-data added; statement unchanged
- 2026-11-16 b14: own-earlier-code-order-hurt (evidence+) attached from Commit0, supporting the verified qualifier; statement unchanged
- 2026-11-16 f-b14: own-earlier-code-order-hurt detached and moved to the new idea own-unchecked-output-compounds (verifier b14); supports relation added from there; statement unchanged
- 2026-11-16 b20: discoverable-trap-measured-nothing (evidence-) attached from ECC; statement unchanged
- 2026-11-16 b24: one-line-made-agents-use-the-browser (evidence+) attached from SWEeper-Bench; statement unchanged
- 2026-11-16 b26: evidence attached from NITR; statement unchanged
- 2026-11-16 b30: answers-without-looking-wrong (evidence+) attached from Same Context, Different Agents; statement unchanged
- 2026-11-16 b34: Implementations line from the Ramp background agent post; statement unchanged
- 2026-11-16 b42: refined with the review-comment reply study; statement unchanged
- 2026-11-16 b50: refined with TestPrune; issue-test-subset-by-set-cover (technique) attached; statement unchanged
- 2026-11-16 b51: refined with SLUMP (two lines); emergent-spec-lowered-faithfulness, commitments-store-recovered-faithfulness (evidence+) and ast-count-of-module-reuse (technique) attached; statement unchanged
- 2026-11-16 b52: refined with LibraryDesignBench; four evidence items attached; statement unchanged
- 2026-11-16 b52: four findings attached from the precedent-or-intent paper; statement unchanged
- 2026-11-16 b54: refined with Willison's agentic engineering patterns; statement unchanged
- 2026-11-16 b54: hoard-working-examples (technique) attached from Willison's agentic engineering patterns; statement unchanged
- 2026-11-16 b55: refined, Implementations line from NL2Contract
- 2026-11-16 b57: refined with OpenSpec; statement unchanged
- 2026-11-16 f-b52: local-precedent-count-drove-adoption and open-repos-followed-local-precedent changed to evidence- and agents-shared-defaults-without-precedent dropped (verifier b52, logs 7854, 7859, 7860); rewording proposed; statement unchanged pending sign-off
- 2026-11-17 b73: refined with the aider repo study; statement unchanged
- 2026-11-17 b73: refined with the ChatUniTest repo study; statement unchanged
- 2026-11-17 b74: agent-prs-more-semantic-redundancy (evidence+) and max-similarity-redundancy-score (technique) attached from the agent PR redundancy study; statement unchanged
- 2026-11-17 b74: undefined-reference-dominates-ai-correctness-issues attached as evidence+ from the AI commit debt study; statement unchanged
- 2026-11-17 b79: earlier-tests-shown-beat-ask-different (evidence+) attached from the ULT benchmark paper; statement unchanged
- 2026-11-17 b97: refined with the TestEval repo study; statement unchanged
- 2026-11-18 b149: refined with the pnpm repo study; statement unchanged
- 2026-11-18 c: agents-fall-back-on-shared-defaults demoted to finding agents-fall-back-on-shared-defaults, attached here (An observation ('agents fall back on their own implementation defaults', shared across providers), not a rule; it supports 'tell it to build on' what the workspace holds, since without precedent the agent defaults.)
- 2026-11-16 p: owner accepted proposal build-on-what-the-workspace-holds@f-b52; statement replaced
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-27 evaluation closeout: relation why (to separate-retrieval-from-use) revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); Atlas recording at the evaluation theme closeout.
