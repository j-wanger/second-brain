---
name: Use execution evidence where behaviour must be shown
aliases: [runtime verification, execute before review, run the product]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: grade-by-world-evidence, type: overlaps, why: "shared: judge by evidence suited to the claim, not by what is said; differs: that one covers verdicts generally, this one says reading code alone cannot show all runtime behaviour"}
  - {to: union-of-checkers-catches-more, type: supports, why: "running the product is a differently built checker; another static reader of the same kind adds only what its measured contribution shows"}
---
Reading a change cannot show all of how it behaves when run. Where behaviour matters, use execution evidence suited to the claim, without an unsafe or production run merely to verify; static checks still prove bounded claims.

## Implementations
- notes/items/heal-dev-benchmark.md: replays 236 real PRs; a runtime hunter drives each product through UI, API and jobs and proves each defect with a failing test, against diff-reading reviewer bots
- notes/items/arxiv-org-abs-2604-19049.md: Refute-or-Promote's mandatory empirical gate: no candidate bug reaches disclosure without a running test or proof of concept
- notes/items/gh-othmanadi-planning-with-files.md: one end-to-end check that hook-injected text actually reached the model beats many unit tests of the hook scripts (the note's lesson, unmeasured)
- notes/items/developers-googleblog-com-en-meet-jules-sharpest-critic-and-most-valuable-ally.md: a tool-free, patch-only critic cannot see failures from tests outside the change, repo-wide readers or another platform (observed in one project's lost review rounds, uncounted)
- notes/items/gh-vercel-labs-agent-browser.md: a dogfood skill runs exploratory QA on the running app in init, auth, orient, explore and document steps and writes a report with screenshots and repro steps per issue (unmeasured)
- notes/items/developers-googleblog-com-en-meet-jules-sharpest-critic-and-most-valuable-ally.md: a tool-free, patch-only critic cannot see failures from tests outside the change, repo-wide readers or another platform (inferred)
- sources/repos/CapeOfGoodCode__prepush-ci.md: an attack loop installs the change as users will and tries 5 to 8 user states (unmeasured)
- sources/repos/Kesin11__actions-timeline.md: a project skill verifies a feature by collecting real CI run logs with one script and checking the tool's output against them for time and log consistency (unmeasured)
- +10 more like these: notes/items/simonwillison-net-guides-agentic-engineering-patterns.md; sources/repos/MykytaStel__repopilot.md; sources/repos/OpenHands__extensions.md; sources/repos/Piebald-AI__claude-code-system-prompts.md; sources/repos/anthropics__claude-agent-sdk-python.md; sources/repos/ccusage__ccusage.md; sources/repos/eous__turnstone-memory.md; sources/repos/gastownhall__beads.md; sources/repos/nrwl__nx.md; sources/repos/voidzero-dev__vite-plus.md
- notes/items/simonwillison-net-guides-agentic-engineering-patterns.md: agentic manual testing: since passing tests do not show code works as intended, the agent runs edge cases, curls a dev server or drives a browser, then pins each bug found with a red/green test (unmeasured)
- sources/repos/MykytaStel__repopilot.md: agent-integration claims record whether the evidence is configuration, a scripted protocol or an actual client session, and never promote one level to another (unmeasured)
- sources/repos/OpenHands__extensions.md: a QA agent kept apart from CI and code review must run the software as a user would, not run tests, and not count --help output as functional proof (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a prompt says type checks and tests verify code, not feature, correctness; a UI change is checked in a browser, or the agent says it could not test it (unmeasured)
- sources/repos/anthropics__claude-agent-sdk-python.md: a verify skill has the agent run side-effecting release scripts against stub curl and bash on a temp PATH with an isolated HOME, never the real installer (unmeasured)
- sources/repos/ccusage__ccusage.md: ccusage's debug skill runs a rendering change in a real terminal pane and reads it back, since piped stdout takes different width, colour and progress branches (unmeasured)
- sources/repos/eous__turnstone-memory.md: before accepting a review finding reasoned from reading, probe the real path and ask what the probe would show if the bug did not exist; a reviewer's fix is a draft to test (unmeasured)
- sources/repos/gastownhall__beads.md: contributor rules for agents require evidence that a change works end to end, since passing unit tests alone is not evidence (unmeasured)
- sources/repos/nrwl__nx.md: an agent-driven dependency migration ends by default with a final check that the touched projects still lint, build and pass unit tests (unmeasured)
- sources/repos/voidzero-dev__vite-plus.md: the fix agent may return fixed only when the original reproduction, a regression test and relevant checks pass, and must leave only intended changes, since the action stages every changed file (unmeasured)

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark; no idea held that static reading cannot prove runtime behaviour
- 2026-11-16 b54: refined with Willison's agentic engineering patterns; statement unchanged
- 2026-11-16 f-b48: statement hedged (verifier b48, log 7068): running is preferred where the change runs in the product; static review still covers files the product never runs, per the attached evidence-
- 2026-11-16 b51: refined with Refute-or-Promote; one-executed-test-beat-unanimous-reviewers (evidence+) and proof-of-concept-measured-itself (evidence-) attached; statement unchanged
- 2026-11-16 b52: evidence attached from AgentSWE; statement unchanged
- 2026-11-16 b52: evidence attached from BOBA; statement unchanged
- 2026-11-16 m-b51: union-merge damage repaired: a second History section and a duplicated created line removed, and the b54 Willison line moved back under Implementations; statement unchanged
- 2026-11-16 f-b55: refined with S*, moved from the dropped judge-on-executed-outputs with its technique and finding (verifier b55, logs 8409, 8410, 8413); statement unchanged
- 2026-11-16 b64: reading-missed-selection-boundary-bugs (evidence+) attached from the Zed CI refactor study; statement unchanged
- 2026-11-16 f-fix-b59: S* Implementations line removed (verifier fix-b59, log 9658): it restated the technique distinguishing-inputs-pairwise-judge and the finding executed-selection-beat-predicted-outputs, both attached here; statement unchanged
- 2026-11-17 f-b64: reading-missed-selection-boundary-bugs attached as evidence-; 'static review still covers' hedged to 'may cover' (verifier b64, log 9968)
- 2026-11-17 b72: execution-beat-static-verifier-on-compiled-code (evidence+) attached from Dockerless; statement unchanged
- 2026-11-17 b75: refined with the Jules critic post; label-findings-patch-visible attached; statement unchanged
- 2026-11-17 b81: refined with vercel-labs/agent-browser; statement unchanged
- 2026-11-17 f-b75: verifier b75 (log 11589): Jules line no longer cites one project's lost review rounds, which belong in the consumption layer; stated as inference; statement unchanged
- 2026-11-17 b90: refined with the prepush-ci repo; statement unchanged
- 2026-11-17 b95: self-checking-task-author-more-valid (evidence+) attached from the Reef repo study; statement unchanged
- 2026-11-17 b97: refined with actions-timeline; statement unchanged
- 2026-11-17 b99: refined with the RepoPilot repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands QA plugin; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b113: refined with the Claude Agent SDK repository; statement unchanged
- 2026-11-17 b118: refined with the ccusage repo; statement unchanged
- 2026-11-17 b123: Implementations line from the turnstone-memory repo study
- 2026-11-17 b127: refined; Implementations line from the beads repo study; statement unchanged
- 2026-11-18 b144: refined with the Nx repo; statement unchanged
- 2026-11-18 b162: refined with the Vite+ repo study; statement unchanged
- 2026-11-18 c: stub-only-what-the-agent-sandbox-lacks demoted to technique stub-only-what-the-agent-sandbox-lacks, attached here ('let the build detect that sandbox and stub only the missing step, so the agent can still run the build and its local checks' is one repo's way to keep running the change possible, which run-the-change-to-verify decides ('spend extra verification on running it').)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/4 (sources/owner/2026-11-26-walkthrough-verification-4-evidence.md); reviewer-accepted wording (review/verification-4-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/4 (review/verification-4-metadata-2026-11-26.json): relation why (to grade-by-world-evidence); relation why (to union-of-checkers-catches-more)
