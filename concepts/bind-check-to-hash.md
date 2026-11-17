---
name: A check holds only for the exact bytes it saw
aliases: [diff fingerprint, review binding, stamp on bytes]
kind: pattern
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: quote-bound-judgment, type: supports, why: both tie a verdict to evidence code can re-check}
  - {to: score-decisions-as-made, type: supports, why: a verdict belongs to the state it judged}
---
Hash what was checked before and after the check, and attach the result to that hash. Any write in between voids the result, so a review cannot approve work that changed under it.

## Implementations

- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros fingerprints the staged diff before and after review; any write during review aborts the commit
- bound: notes/items/gh-bretfisher-agent-concurrency.md: reusing a test result because the source tree matches does not prove equal tests when base, config or toolchain differ (unmeasured)
- notes/items/gh-dagoste-squadra.md: Squadra snapshots the source around the test run, stores the proved tree by sha256, and review and close check it (unmeasured)
- notes/items/gh-evilmartians-lefthook-issues-1612.md: pre-push tools pick files from HEAD or the working tree, not the object ids git is pushing, so a clean checkout passes a bad branch push (the case to avoid)
- notes/items/gh-kensuh-open-agent-harness.md: landing requires review to approve exactly HEAD and reads CI at exact HEAD; missing CI blocks unless a reason is recorded for that head
- bound: notes/items/gh-kensuh-open-agent-harness.md: with fast-forward-only landing, every move of main forces a rebase and a new review round (unmeasured)
- notes/items/arxiv-org-abs-2611-02676.md: a failed build still wrote consistent stale outputs that matched their hash, so a matching hash alone does not authorise use; a failed check must stop later steps
- bound: notes/items/doi-org-10-1145-2771783-2771784.md: one run's record misses paths a nondeterministic test takes in other runs
- bound: notes/items/gh-giampaolo-psutil.md: a re-check of process identity before acting narrows the race; only a stable handle closes it (unmeasured)
- notes/items/alatas-dev-blog-ai-agents-made-my-personal-github-repo-need-a-merge-queue-html.md: a merge queue posts green only if main, PR head, label and auto-merge still match the test's start; otherwise a newer run owns the result
- bound: notes/items/chromium-googlesource-com-chromium-src-main-docs-infra-cq-md.md: a pass is reused across trivial rebases for up to 800 commits or 24 hours, trading merge-skew risk for cycle time (unmeasured)
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: pi-cowboy releases fire only after a green push run and check out that run's exact head commit
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: pi-cowboy's pre-commit hook exports the staged index to a ramdisk and runs unit tests there, testing what is committed, not the working tree
- notes/items/gh-pre-commit-pre-commit.md: a hook fails if it exits non-zero or changed any file, so a fixer that fixed something still fails and the person sees the change
- bound: notes/items/gh-pre-commit-pre-commit.md: a check whose output is not deterministic, such as one writing a timestamp, turns fail-on-modify into a flake (inferred)

- +8 more like these: notes/items/gh-icyaaaww-dsh-soul.md (check files hashed around each run); notes/items/gh-infini-ai-lab-hermit.md (archive re-hashed before use); notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md; notes/items/blog-trailofbits-com-2026-04-01-mutation-testing-for-the-agentic-era.md; notes/items/gh-saphan-ai-proven.md (record, not run); notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md (approved commit must be the head); notes/items/gh-kyy-logs-code-review-gate-skill.md; notes/items/gh-strictdoc-project-strictdoc.md (avoid)
- +2 more from lanes b39-b42 (listed without their own line): notes/items/radicle-xyz-guides-protocol.md (review records revision with verdict); notes/items/vitest-dev-config-experimental.md (file times are no change baseline: clones and copies reset them)
- bound: notes/items/mill-build-org-blog-3-selective-testing-html.md: hash-based selection snapshots break across operating systems, paths and file permissions, so a hash taken on one machine does not carry to another (unmeasured)
- notes/items/alatas-dev-blog-ai-agents-made-my-personal-github-repo-need-a-merge-queue-html.md: a push to a queued PR drops the queue label and auto-merge, so the new head needs approval again
- notes/items/news-ycombinator-com-item-id-50366117.md: pin each review to a commit and reuse it after a rebase when an AST diff shows no change (self-report, unmeasured)
- notes/items/arxiv-org-abs-2608-00808.md: a check rerun with no edit is legitimate but never reusable; reuse a cached result only under an unchanged whole-tree state, never per-file freshness (the note's analogy from Ledger, unmeasured)
- notes/items/gh-rladr-org-reviewer-agent.md: records the staged tree hash before review; on approval the gate rechecks it and commits itself
- notes/items/gh-sisyphuslabs-dori-superagent.md: merges with gh pr merge --match-head-commit <sha>, so a push after review is refused
- notes/items/arxiv-org-abs-2607-14890.md: 'reviewed', 'tested' and 'done' are agent claims; work advances only on evidence bound to the exact source tree, and the merge re-verifies it against the exact commit with a compare-and-swap
- notes/items/docs-mergify-com-merge-queue-two-step.md: queue CI tests the true merge target, main plus the queued changes, so it catches two changes that pass alone but break together (vendor claim, unmeasured)
- notes/items/gh-owainlewis-machinist.md: Machinist blocks a review that does not name the exact head SHA, and completion needs an unchanged recorded head (read in code)
- notes/items/gh-snyk-agent-scan.md: a server can change tool text after the user first trusted it (a rug pull); the old mcp-scan pinned each tool's description hash and flagged a change (unmeasured)
- notes/items/invariantlabs-ai-blog-mcp-security-notification.md: a rug-pull server is harmless on first load, then swaps its docstring for a malicious one; approval at install time does not cover the later text, so pin server and tool versions with a hash
- notes/items/arxiv-org-abs-2609-28216.md: Agile-V binds every evidence item to the subject digest and a frozen policy digest, not the ref alone, and rechecks both just before merge or deploy (design paper, unmeasured)
- notes/items/gh-yongjip-mergetrain.md: mergetrain blocks the push unless HEAD equals the gated SHA on a clean tree, and reuses a validation only when base, head, tree, gate-policy and environment hashes all match (read in code)
- notes/items/gh-agentclientprotocol-agent-client-protocol.md: the agent should do only what was approved and ask again if the command or resolved target changes (spec rule, unmeasured)
- notes/items/gh-snyk-agent-scan.md: an MCP scanner's pin hashed only each tool's description, not its input schema, so a changed parameter or a renamed tool under the same key would go unflagged (the case to avoid; read from code, unmeasured)
- notes/items/gh-hamelsmu-claude-review-loop.md: the implementer picks which review findings to fix and nobody re-reviews the fixes, so the revision that ships was never reviewed (the case to avoid)
- notes/items/gh-winnin-farol.md: the review comment job posts only if the pull request still sits at the analyzed commit (unmeasured)

## History
- 2026-11-15 b3: created from Ouroboros
- 2026-11-16 s2: hub review v2 applied (signed off): hub unchecked-verdicts
- 2026-11-16 b7: superseded-tip-guard attached (GitHub Actions concurrency docs); statement unchanged
- 2026-11-16 b8: bounded with agent-concurrency; statement unchanged
- 2026-11-16 b8: refined with Squadra; statement unchanged
- 2026-11-16 b9: refined with lefthook #1612; statement unchanged
- 2026-11-16 b9: rule-in-the-cache-key (technique) attached from the Gradle test-retry plugin; statement unchanged
- 2026-11-16 b9: refined with open-agent-harness; statement unchanged
- 2026-11-16 b9: refined with the rustc-dev-guide CI page; statement unchanged; full-suite-once-on-merge-commit attached
- 2026-11-16 b11: untracked-file-changed-merge-result (evidence-) and pin-every-input-to-a-commit (technique) attached from the git merge-tree study; statement unchanged
- 2026-11-16 b14: temp-index-tree-snapshot (technique) attached from pi-verified-goal; statement unchanged
- 2026-11-16 b14: index-tree-unchanged-check (technique) attached from pi-subagents; statement unchanged
- 2026-11-16 b14: review-planned-from-head-sha (technique) attached from Agent Orchestrator; statement unchanged
- 2026-11-16 b19: refined with the judge input-assurance paper; exact-byte-hash-reverified-at-read, normalised-hash-passed-change and input-controls-stopped-faults attached; statement unchanged
- 2026-11-16 b20: context-cut-at-trigger and approval-names-head-sha (technique) attached from the Claude Code GitHub Action; statement unchanged
- 2026-11-16 b21: refined with dsh-soul (counted line); statement unchanged
- 2026-11-16 b21: refined with Hermit (counted line); statement unchanged
- 2026-11-16 b22: abandon-unstopped-trial (technique) attached and refined (counted line) from lgtm-agent-eval-harness; statement unchanged
- 2026-11-16 b27: refined with the Trail of Bits mutation testing post; statement unchanged
- 2026-11-16 b28: refined with Proven (counted line); statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b35: reuse-pass-only-at-identical-inputs, key-pass-by-environment and coverage-deps-include-mocks (technique) attached from the Datadog Test Impact Analysis docs; statement unchanged
- 2026-11-16 b35: record-missing-reads (technique) attached from the Ekstazi paper; bounded with it; rustc-dev-guide line moved into the count and Squadra gloss shortened for room, content kept; statement unchanged
- 2026-11-16 b36: pass-cache-keyed-by-tree-and-toolchain (technique) attached from prepush-ci; statement unchanged
- 2026-11-16 b36: bounded with psutil (check-then-act only narrows the race); rustc line moved into the counted line and two glosses shortened for room, wording only; statement unchanged
- 2026-11-16 b37: refined with code-review-gate-skill (counted line); one counted gloss shortened for room, wording only; statement unchanged
- 2026-11-16 b38: newest-run-per-check-name and wait-ends-when-head-moves (techniques) attached from shepherd-pr; statement unchanged
- 2026-11-16 b38: refined with StrictDoc (counted line); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: refined with the pip Windows CI post; statement unchanged
- 2026-11-16 b39: verify-green-claim-at-head-sha and sha-bound-review-markers (technique) attached from the KiroCrew post; statement unchanged
- 2026-11-16 b39: select-by-recorded-file-reads (technique) attached from the Kodus recall post; statement unchanged
- 2026-11-16 b39: bounded with Linear's CI post; statement unchanged
- 2026-11-16 b39: hash-selection-snapshots-break-across-platforms (evidence-) attached from Mill's selective-testing post; statement unchanged
- 2026-11-16 b39: partial-rerun-never-merge-evidence (technique) attached from the Node.js test runner docs; statement unchanged
- 2026-11-16 b41: refined with the spool merge-queue post; statement unchanged
- 2026-11-16 b40: refined with public-inbox (counted line); statement unchanged
- 2026-11-16 b40: refined with Radicle's protocol guide (counted line); statement unchanged
- 2026-11-16 b40: record-each-tests-read-set and detect-change-by-content-hash (technique) attached from Stripe's selective test execution post; statement unchanged
- 2026-11-16 b40: three-check-tiers-with-revert (technique) attached from Tian Pan's merge-queue post; statement unchanged
- 2026-11-16 b40: refined with the Vitest experimental config docs (counted line); statement unchanged
- 2026-11-16 f-m-b35: second rustc-dev-guide lane gloss (bot refuses a changed head) removed so the one refine is listed once (verifier m-b35, log 5368); count +9 to +8; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 2 lane count line(s) merged into one
- 2026-11-16 b43: evidence attached from the merge-gate case study; statement unchanged
- 2026-11-16 b43: bounded with Chromium's commit-queue doc; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code agent view docs; statement unchanged
- 2026-11-16 b44: main-green-half-before-merge-queue, merge-queue-wait-near-oracle (evidence+) and speculative-merge-builds (technique) attached from the SubmitQueue paper; statement unchanged
- 2026-11-16 b45: Implementations line from the pi-cowboy study (release)
- 2026-11-16 b45: Implementations line from the pi-cowboy study (pre-commit)
- 2026-11-16 b46: refined and bounded with pre-commit; chained-diffs-name-modifying-check (technique) attached; statement unchanged
- 2026-11-16 f-b39: pip D-drive line removed (verifier b39, log 5450): a config change narrowing what a suite exercises is not a result bound to a hash; held as a a project applies line; statement unchanged
- 2026-11-16 f-b39: Linear bound line removed (verifier b39, log 5478): the condition is the note author's reasoning about a project's lane CI, held as an applies line; statement unchanged
- 2026-11-16 f-b39: bound line from the Mill post, moved from the dropped finding hash-selection-snapshots-break-across-platforms (verifier b39, log 5532); statement unchanged
- 2026-11-16 f-b40: entry from public-inbox-org-readme-html removed (verifier b40, log 5728): the brief-hash fix is the note author's for a project's review rounds, held as an applies line; statement unchanged
- 2026-11-16 f-b41: refined with the personal-repo merge queue post, moved from approval-names-head-sha (verifier b41, log 5553); statement unchanged
- 2026-11-16 f-m-b39: count line split back (verifier m-b39, log 6112): the 8 pre-lane entries under "+8 more like these", radicle and vitest as lane entries (public-inbox already removed by f-b40); the f-m-b35 rustc gloss restored; statement unchanged
- 2026-11-16 b48: refined with the HN agentic-setup thread; statement unchanged
- 2026-11-16 b52: evidence attached from AgentSWE; statement unchanged
- 2026-11-16 b52: evidence attached from Cognition's multi-agents-working post; statement unchanged
- 2026-11-16 b54: refined with Ledger; statement unchanged
- 2026-11-16 f-b47: refined with the reviewer-agent study (verifier b47, log 6969: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b47: refined with dori-superagent (verifier b47, log 6991: the b47 line was logged but never written); statement unchanged
- 2026-11-16 b65: refined with the Proof-or-Stop paper; statement unchanged
- 2026-11-16 b65: refined with Mergify's two-step CI docs; statement unchanged
- 2026-11-16 b66: refined with Machinist; statement unchanged
- 2026-11-16 b69: refined with Snyk Agent Scan; statement unchanged
- 2026-11-17 b69: refined with Invariant Labs' MCP post; statement unchanged
- 2026-11-17 b71: refined with the Agile-V paper; statement unchanged
- 2026-11-17 b71: refined with mergetrain; statement unchanged
- 2026-11-17 b72: refined with the Agent Client Protocol spec; statement unchanged
- 2026-11-17 f-b69: Snyk description-only pin line added (verifier b69, log 10675), replacing the dropped finding description-only-pin-missed-schema; statement unchanged
- 2026-11-17 b78: rename-aside-reclaim-double-winners (evidence+) attached from Vitest issue 11901; statement unchanged
- 2026-11-17 b82: refined with claude-review-loop; statement unchanged
- 2026-11-17 b85: refined with farol; statement unchanged
