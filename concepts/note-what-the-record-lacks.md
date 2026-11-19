---
name: Note only what the primary record cannot show
aliases: [decision notes, derive views from git]
kind: principle
parent: derived-knowledge-checkable-against-origin
theme: agent-memory
hubs:
  - {hub: derived-memory-drifts, role: primary}
relations:
  - {to: parallel-tasks-collide-in-shared-files, type: overlaps, why: "shared: rebuild derived views, never commit them; differs: that one measures the merge conflicts committed views cause"}
---
When a full record already exists, such as git history, rebuild views from it and write notes only for what it cannot show, such as rejected alternatives.

## Implementations
- notes/items/gh-antoga-agents-contract.md: the note's filter: loaded context should carry what the agent cannot recover by reading the repo; derivable facts at most save turns (inferred)
- notes/items/arxiv-org-abs-2508-00031.md: GCC v2 skill rebuilds context from git show and stores only an intent line and an optional decision note per commit
- notes/items/arxiv-org-abs-2602-11988.md: repo context files mostly repeat existing docs; generated files helped (+2.7 points) only once the repo's docs were deleted
- notes/items/gh-itsallcode-openfasttrace.md: OpenFastTrace computes the requirement trace from committed specs and code tags in CI, keeps it as a run artifact and commits nothing derived (unmeasured)
- notes/items/git-scm-com-docs-git-merge-tree.md: a per-file merge driver sees three versions of one file, never the merged sources, so it cannot rebuild a generated file such as a code map; stop committing generated files and regenerate them instead
- notes/items/gh-orchestratorinc-agent-orchestrator.md: only facts are stored (activity state, PR, check and comment rows); display status is computed from them on every read with a fixed precedence and never stored (unmeasured)
- notes/items/docs-github-com-en-code-security-how-tos-secure-your-secrets-prevent-future-leak.md: write the split between guards (credentials server-side, identity and paths local) where the hook is declared, so nobody later adds a duplicate scanner 'for completeness' (unmeasured)
- notes/items/go-dev-wiki-watchflakes.md: stateless; rereads dashboards
- notes/items/gh-openai-symphony.md: state rebuilt on restart
- notes/items/gh-changesets-changesets.md: changesets stores no author in a change file; it finds the adding commit with git log --diff-filter=AC --follow
- +8 more like these: notes/items/gh-tencent-skillhone.md (decision records, unmeasured); notes/items/docs-claude-com-en-docs-claude-code-memory.md; notes/items/code-claude-com-docs-en-remote-control.md (owner status line built from tool output, unmeasured); notes/items/blog-aspect-build-bazel-can-write-to-the-source-folder.md (committed derived copies go stale); notes/items/dikrana-dev-blog-agent-memory-revisited.md (rationale in commit and PR text, unmeasured); notes/items/factory-ai-using-linters-to-direct-agents.md (check the invariant, commit no map); notes/items/gh-adamtornhill-code-maat.md; notes/items/gh-strictdoc-project-strictdoc.md (trace views generated into an ignored folder)
- +2 more from lanes b39-b42 (listed without their own line): notes/items/public-inbox-org-readme-html.md (indexes rebuilt from git, unmeasured); notes/items/seroter-com-2026-07-22-how-to-share-agentic-coding-artifacts-with-your-teammates.md (decisions and why committed for teammates' agents, unmeasured)
- notes/items/openhands-dev-blog-20260506-the-verification-stack.md: committed PR-only derived files need a refresh step on every fix push and a cleanup workflow on main; not committing them removes both (the note's reading)
- notes/items/arxiv-org-abs-2610-38244.md: the authors argue a repository should record the rationale and priority behind a design choice, not only the choice, because agents copy whatever pattern they see (unmeasured)
- notes/items/arxiv-org-abs-2608-00808.md: resume a stopped agent with a view computed from git and check output (tree hash, files changed since base, each check's result with its tree), not the transcript or a summary (the note's proposal, unmeasured)
- notes/items/gh-tillmeier-claude-code-guardrails.md: keeps a Rejected - do not rebuild list beside each guard, with the measured reason each approach was rejected
- notes/items/liao-gg-blog-agents-dont-need-memory.md: the guidance prompt says to record only what the code cannot show, rewrite in present tense rather than append, split docs that lose focus and delete finished plans (unmeasured)
- notes/items/code-claude-com-docs-en-monitoring-usage.md: telemetry is forward-only, so do not stand up a collector to answer what existing transcripts already hold; keep those transcripts past their 30-day default deletion instead
- sources/repos/AntoGA__agents-contract.md: the template tells authors to keep the rules file short, holding only what the agent cannot quickly derive from the code; the authors read their A/B the same way (unmeasured beyond 5 runs)
- sources/repos/EveryInc__compound-engineering-plugin.md: a session learning is written into the repo only if a future engineer reading the final code, tests and docs would still likely repeat the mistake without it (unmeasured)

- sources/repos/ImprintLab__git-context-controller.md: the released skill: the hash points to git truth, intent says why, and a note holds only decisions git cannot capture, such as rejected alternatives (unmeasured)
- sources/repos/aerovato__operator-memory.md: the shipped preamble prompt tells the agent to record only contracts, invariants and decisions the code does not show, and to rewrite changed truth in place in the present tense (unmeasured)
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD's project-context files store only what is costly to derive (intent, rationale, rejected options, policy, pitfalls); what the agent can read first-hand is read live, since a stored copy goes stale (unmeasured)
- sources/repos/javierbrea__eslint-plugin-boundaries.md: where a lint config enforces layering, agent files point at the config as ground truth and state only the intent, rather than paraphrasing the policy in prose (unmeasured)
- sources/repos/kirodotdev__KiroCrew.md: a memory row is worth keeping only when it is useful later and cannot be read back from another source such as GitHub, git or a work ledger (a draft design rule, unmeasured)
- sources/repos/opendev-to__opendev.md: the memory prompt forbids saving code patterns, file paths, git history, fixes already in the code or anything in AGENTS.md, since each can be read from the source (unmeasured)
- sources/repos/webpro-nl__knip.md: an agent-facing performance guide lists measured dead ends ("don't re-chase") and load-bearing glob and gitignore code ("don't simplify"), each with the reason it exists (unmeasured)

## History
- 2026-11-15 b2: created from GCC's v2 skill, partial overlap with raw-value-summary-key
- 2026-11-15 s1: supports relation to derived-knowledge-checkable-against-origin turned into parent; sibling overlap with raw-value-summary-key dropped; project content moved to consumption layer
- 2026-11-16 s2: hub review v2 applied (signed off): hub derived-memory-drifts
- 2026-11-16 b5: refined with the AGENTS.md evaluation; statement unchanged; a context file is a note over the repo and pays off only for what the repo's docs do not already show
- 2026-11-16 b7: refined with GitHub push protection docs; statement unchanged; a rejected duplicate recorded where it would be added
- 2026-11-16 b8: refined with Go's watchflakes; statement unchanged
- 2026-11-16 b8: refined with OpenFastTrace; statement unchanged
- 2026-11-16 b11: refined with the git merge-tree study; statement unchanged
- 2026-11-16 b12: refined with the Remote Control docs; statement unchanged
- 2026-11-16 f-b12: Remote Control line corrected: the launched workers are invisible to the remote phone view, not to the agent (verifier b12: reason misattributed); statement unchanged
- 2026-11-16 b14: refined with Agent Orchestrator; statement unchanged
- 2026-11-16 b22: refined with Symphony; the list passed 8 lines, so a counted line now holds watchflakes and Symphony; statement unchanged
- 2026-11-16 b24: refined with SkillHone (counted line); symphony and remote-control glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b31: refined with the Claude Code memory docs (counted line); statement unchanged
- 2026-11-16 b33: overlaps relation to parallel-tasks-collide-in-shared-files added; generated-files-drove-lane-conflicts attached; statement unchanged
- 2026-11-16 b34: Implementations lines from the Bazel source-folder post (commit a generated file only when a reader sees only the source tree; the post admits a committed copy goes stale until tests run), counted in the overflow; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: refined with Agent Memory, Revisited (counted line); statement unchanged
- 2026-11-16 b35: refined with Factory's linters post (counted line); statement unchanged
- 2026-11-16 b35: refined with the Code Maat repo (counted line, path only for room); statement unchanged
- 2026-11-16 b38: refined with StrictDoc (counted line); check-builds-cleanly-not-matches-copy and diff-view-from-two-builds (techniques) attached; statement unchanged
- 2026-11-16 b38: draft-generated-output-in-ci-summary (technique) attached from the towncrier study; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b40: refined with public-inbox (counted line); statement unchanged
- 2026-11-16 b40: refined with Seroter's agent-artifact sharing post (counted line); fixed-shape-task-summary (technique) attached; statement unchanged
- 2026-11-16 f-m-b35: GitHub secret-protection entry unfolded back to its full line (verifier m-b35, log 5385); watchflakes and symphony entries written out as full lines with glosses unchanged so the counted line sits past the first 8; count +11 to +8; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 2 lane count line(s) merged into one
- 2026-11-16 b45: Implementations line from changesets; statement unchanged
- 2026-11-16 f-m-b39: count line split (verifier m-b39, log 6135): the 8 pre-lane entries under "+8 more like these", public-inbox and seroter as "+2 more from lanes b39-b42"; statement unchanged
- 2026-11-16 b48: refined with OpenHands' verification-stack post; statement unchanged
- 2026-11-16 b52: refined with the precedent-or-intent paper; statement unchanged
- 2026-11-16 b54: refined with Ledger; statement unchanged
- 2026-11-16 f-b47: refined with claude-code-guardrails (verifier b47, log 7017: the b47 line was logged but never written); statement unchanged
- 2026-11-16 b61: refined with Liao's agent-memory post; statement unchanged
- 2026-11-16 b65: refined with Claude Code's monitoring docs; statement unchanged
- 2026-11-17 f-b73: verifier b73 (logs 11204, 11205): agents-contract line and contract-changed-only-underivable-rule (evidence+) moved here from the dropped load-only-what-the-agent-cannot-derive; statement unchanged
- 2026-11-17 b83: git-notes-attribution-loses-records (evidence+) attached from the Agent Trace spec study; statement unchanged
- 2026-11-17 b88: refined with the agents-contract repo itself; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the compound-engineering plugin repo study
- 2026-11-17 b95: model-writes-only-what-tools-cannot-capture (technique) attached from the MemTrace repo study; statement unchanged
- 2026-11-17 b95: refined, Implementations line from the git-context-controller repo study; commit-then-index-entry (technique) attached
- 2026-11-17 b110: refined with the operator-memory repo study; statement unchanged
- 2026-11-17 b117: refined with the BMAD-METHOD repo study; statement unchanged
- 2026-11-17 b133: refined with the eslint-plugin-boundaries repo study; statement unchanged
- 2026-11-18 b135: refined with the KiroCrew repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenDev repo study; statement unchanged
- 2026-11-18 f-b163: refined with the knip repo study (verifier b163, log 21632: moved from the dropped record-dead-ends-and-load-bearing-code); statement unchanged
