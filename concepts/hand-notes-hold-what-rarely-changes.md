---
name: Hand-written notes hold only what rarely changes
aliases: [codemap, ARCHITECTURE.md, invariants as absences]
kind: principle
parent: note-what-the-record-lacks
theme: agent-memory
hubs:
  - {hub: derived-memory-drifts, role: primary}
relations:
  - {to: propagate-invalidation, type: supports, why: fast-changing detail left in a hand note goes stale unless tied to its source (via hash-bound-doc)}
---
A hand-written note over a changing record keeps only what changes rarely: the coarse map, boundaries and invariants, often stated as absences. Fast-changing detail is generated from the record or checked against it.

## Implementations
- notes/items/matklad-github-io-2021-02-06-architecture-md-html.md: ARCHITECTURE.md names coarse modules without linking them, calls out invariants such as "the model layer does not depend on the views", and is revisited a few times a year; rust-analyzer's version saw 1 to 5 edits a year
- bound: notes/items/arxiv-org-abs-2611-09802.md: a stale procedure line names no missing file, so no path check against the record catches it; correct it in the change that moves the procedure (unmeasured)
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: hand-kept flake counts drifted into three formats with nothing checking them; compute counts from CI records instead (the case to avoid)
- sources/repos/MSR-Orchard__execcritic.md: ExecCritic's README says batch_resolve does not validate or persist sanitization status, while the code raises on failure and records it: hand-written detail lagged the code (the case to avoid, unmeasured)
- sources/repos/automazeio__ccpm.md: the next-task script's comment says tasks whose dependencies are closed are ready, while its code readies only tasks with no dependencies: the hand-written comment lags the code (the case to avoid, unmeasured)
- notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md: a generated test map stays out of developers' commits: only one CI job may write it, or it is rebuilt on each build; the committed map's author says its format will not scale
- notes/items/arxiv-org-abs-2609-00006.md: tests that pin inventory (counts, exact strings, lists) decay fast while tests pinning structure endure, which could order test deletions (inferred analogy, unmeasured)
- notes/items/docs-gitlab-com-development-changelog.md: a merged commit message cannot be edited, so commit trailers carry only facts never corrected after landing (unmeasured)
- +11 more like these: notes/items/gh-yawlabs-ctxlint.md; notes/items/arxiv-org-abs-2608-25202.md; notes/items/arxiv-org-abs-2602-20478.md; notes/items/liao-gg-blog-agents-dont-need-memory.md; notes/items/arxiv-org-abs-2605-08435.md; sources/repos/OrchestratorInc__agent-orchestrator.md; sources/repos/agent-of-empires__agent-of-empires.md; sources/repos/apple__container.md; sources/repos/continuedev__continue.md; sources/repos/dotnet__arcade.md; sources/repos/wilsonzlin__fastrender.md
- notes/items/gh-yawlabs-ctxlint.md: ctxlint checks the paths and commands an agent instruction file names against the repo (unmeasured)
- notes/items/arxiv-org-abs-2608-25202.md: keep 'what' in a living spec; mark 'how' (names, files, versions) change-scoped, as it decays (unmeasured)
- notes/items/arxiv-org-abs-2602-20478.md: agents "trust documentation absolutely", so injected specs must be generated from or checked against the code (unmeasured)
- notes/items/liao-gg-blog-agents-dont-need-memory.md: session memory replaced by agent-maintained Markdown docs (standing rules, a doc catalog, a code map) reviewed in git; the loop becomes consult, build, update (unmeasured)
- notes/items/arxiv-org-abs-2605-08435.md: repos commit generated agent rule files, and one runs a generated-files guard before every edit so they are not hand-edited (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: generated contracts and their source win over prose docs for implemented behaviour, and hard rules in the instruction file are enforced by tests (unmeasured)
- sources/repos/agent-of-empires__agent-of-empires.md: a root glossary (each term with words to avoid) plus decision records is the domain context agents read before exploring; created lazily, and agents proceed silently when absent (unmeasured)
- sources/repos/apple__container.md: the CLI's agent skill documents command names and surprising behaviour, never infers subcommands from Docker, and sends the agent to --help instead of pasting flag lists that drift (unmeasured)
- sources/repos/continuedev__continue.md: a pull-request check updates AGENTS.md files with each code change, leaf first, placing each fact at the shallowest node covering all relevant code without repeating children (unmeasured)
- sources/repos/dotnet__arcade.md: an AGENTS.md states that builds and tests may take 90+ minutes and gives explicit timeout values, and tells agents to trust it before searching (unmeasured)
- sources/repos/wilsonzlin__fastrender.md: a per-page progress scoreboard (status, stage timings, hotspot, last good commit) is written by tooling and committed; agents are told never to hand-author it (unmeasured)

## History
- 2026-11-16 b5: created from matklad's ARCHITECTURE.md as a child of note-what-the-record-lacks; adds rate of change as the test for what a hand note may hold
- 2026-11-16 b8: refined with Bun's flaky-tests list; statement unchanged
- 2026-11-16 b24: refined with Test Impact Analysis; statement unchanged
- 2026-11-16 b33: refined with the Harness Engineering source study; inventory-claims-decayed-structure-held attached; statement unchanged
- 2026-11-16 b34: bound line from the stale instruction files study; statement unchanged
- 2026-11-16 b35: refined with GitLab's changelog docs; statement unchanged
- 2026-11-16 b36: instruction-file-drifted-after-refactor (evidence+) attached from the AGENTS.md curator issue; statement unchanged
- 2026-11-16 b39: refined with ctxlint; resolve-named-paths-suggest-renames (technique) attached; statement unchanged
- 2026-11-16 b43: evidence attached from Lessons Outlive Their Failures; statement unchanged
- 2026-11-16 f-b39: ctxlint line limited to what the tool does (verifier b39, log 5408): the claims-over-dates staleness view is the note author's, not ctxlint's; statement unchanged
- 2026-11-16 b56: refined with the spec-driven development study; specs-full-of-implementation-detail attached; statement unchanged
- 2026-11-16 b58: refined with Codified Context; doc-drift-warning-at-session-start and codified-context-usage-and-upkeep attached; statement unchanged
- 2026-11-16 b61: refined with Liao's agent-memory post; statement unchanged
- 2026-11-16 b64: busy-skills-carry-project-files (evidence+) attached from the skill-evolution mining study; statement unchanged
- 2026-11-17 b82: refined with the coding-agent configuration dataset; statement unchanged
- 2026-11-17 b98: refined with the ExecCritic repo study; statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator documentation map; statement unchanged
- 2026-11-17 b111: refined with the Agent of Empires repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the apple/container repo; statement unchanged
- 2026-11-17 b115: refined with the CCPM repo study; statement unchanged
- 2026-11-17 b120: refined with the Continue repo study; statement unchanged
- 2026-11-17 b122: refined with the dotnet arcade repo note; statement unchanged
- 2026-11-17 f-b115: CCPM next-task comment line removed (verifier b115: the source shows the script wrong, not the comment lagging the code; f-b73 already dropped that observation); statement unchanged
- 2026-11-18 b156: skill-doc-drifted-from-code (evidence+) attached from the cap-evolve repo study; statement unchanged
- 2026-11-18 b163: refined with the FastRender repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
