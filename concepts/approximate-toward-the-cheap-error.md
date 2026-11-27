---
name: An approximate check weighs what each error costs in its actual use
aliases: [under-approximate labels, over-approximate selection]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: guard-fails-closed, type: overlaps, why: "shared: an imperfect check is built to fail on the safe side; differs: that one covers a guard that cannot compute its input, this one the direction a working approximation errs"}
  - {to: grader-surfaces-uncertainty, type: supports, why: "an approximate label is reported as information, not turned into a pass"}
  - {to: validate-test-selection-against-full-suite, type: overlaps, why: "shared: a test selector skips work, so its misses must be accounted for; differs: that one decides when a selector may be relied on and how its misses are assessed against broader checks"}
---
When a check must approximate, weigh what each error direction costs in its actual use, with protected guards still failing closed. An informing label's errors still count where they drive consequential decisions.

## Implementations

- notes/items/doi-org-10-1145-3180155-3180164.md: the flaky label's errors are false flaky labels on real regressions (1.5% in the paper), so the label informs and never waives a red
- sources/repos/slopus__happy.md: permissionHandler.ts matches approved shell rules by plain string prefix, so an approved prefix also admits chained commands that begin with it (the case to avoid, unmeasured)
- notes/items/gh-deusdata-codebase-memory-mcp.md: a test selector picks tests from static reach plus per-test coverage and runs all tests when evidence is missing (unmeasured)
- notes/items/julien-danjou-info-blog-your-ci-pipeline-wasnt-built-for-this.md: each finer test selector adds a class of missed tests, so the note prefers one full run per change over a finer dependency graph (unmeasured)
- notes/items/arxiv-org-abs-2606-06284.md: narrowing visible tools or selected tests on hand-declared contracts fails silently by over-filtering when a contract is wrong, so a full fallback stays behind it (the note's reading, unmeasured)
- notes/items/greptile-com-blog-make-llms-shut-up.md: a reviewer's learned suppression never suppresses security and logic issues; the note says only demote non-blocking findings, since one suppressed real finding lets a defect past the review gate (unmeasured)
- sources/repos/BerriAI__litellm.md: duplicate-issue triage returns null when in doubt, since a false flag costs more than a miss (unmeasured)
- sources/repos/CapeOfGoodCode__prepush-ci.md: if a local pass lets CI skip a commit, a missing service fails the check, never skips tests (unmeasured)
- +11 more like these: notes/items/doi-org-10-1145-3180155-3180164.md; sources/repos/DevMortimer__pi-warden.md; sources/repos/Dicklesworthstone__destructive_command_guard.md; sources/repos/BerriAI__litellm.md; sources/repos/CapeOfGoodCode__prepush-ci.md; sources/repos/Piebald-AI__claude-code-system-prompts.md; sources/repos/METR__inspect-agents.md; sources/repos/SprocketLab__slop-code-bench.md; sources/repos/agentclientprotocol__agent-client-protocol.md; sources/repos/pnpm__pnpm.md; sources/repos/slopus__happy.md
- notes/items/doi-org-10-1145-3180155-3180164.md: DeFlaker under-approximates coverage on purpose, since a missed hit only yields a false flaky label, while test selection must over-approximate, since a miss skips a test that could catch a bug
- sources/repos/DevMortimer__pi-warden.md: the code gate deciding whether to spend a judge call favours recall, since a missed ask loses a real warning and an extra ask only costs money (result in ask-gate-halved-judge-calls)
- sources/repos/Dicklesworthstone__destructive_command_guard.md: a command guard treats any span it cannot classify as executed, accepting blocked safe commands over allowed dangerous ones (unmeasured)
- sources/repos/BerriAI__litellm.md: triage prompt says null when in doubt: false flags cost a maintainer more than misses (unmeasured)
- sources/repos/CapeOfGoodCode__prepush-ci.md: a missing service must fail the local check, never skip tests, or pull request CI skips unchecked code (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: when many synced memory files vanish from disk at once, sync withholds all shared deletions, reading it as a wiped folder rather than intent (unmeasured)
- sources/repos/METR__inspect-agents.md: METR's action monitor sets its escalation threshold at 3, below the gap's midpoint, since a false escalation costs one review card and a miss defeats the gate (unmeasured)
- sources/repos/SprocketLab__slop-code-bench.md: the quality judge must find every occurrence and flag doubtful spans at the lowest of five confidence levels, trading precision for recall (unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: the schema parses leniently only where a fallback means less (display annotations, metadata); values the receiver acts on stay strict and fail with an error rather than silently doing something else (unmeasured)
- sources/repos/pnpm__pnpm.md: issue triage marks work ready for an agent only if it could likely finish it correctly in one pass, and picks the more cautious state when evidence sits between states (unmeasured)
- sources/repos/slopus__happy.md: a maintainer skill treats any feedback, 'sure' or a mixed reply as still iterating, never approval, and never batches actions across feedback (unmeasured)

## History
- 2026-11-16 b64: created (partial, overlaps guard-fails-closed) from the DeFlaker study note; no existing idea states the direction-of-approximation choice
- 2026-11-16 b64: fail-open-restore-then-check (technique) attached from the actions/cache study; statement unchanged
- 2026-11-16 b64: exact-cache-key-no-prefix-fallback (technique) attached from the actions/cache study; statement unchanged
- 2026-11-16 b64: refined with Danjou's CI-for-agents post; statement unchanged
- 2026-11-17 b81: rewriting-proxy-fails-open (technique) attached from CliffCompaction; statement unchanged
- 2026-11-17 b83: refined with Greptile; statement unchanged
- 2026-11-17 b84: refined with the causal minimal tool filtering paper; statement unchanged
- 2026-11-17 b84: refined with codebase-memory-mcp; advisory-hook-never-blocks (technique) attached; statement unchanged
- 2026-11-17 b89: Implementations line from the litellm repo note
- 2026-11-17 b90: refined with the prepush-ci repo; statement unchanged
- 2026-11-17 b91: Implementations line from pi-warden
- 2026-11-17 b91: Implementations line from destructive_command_guard
- 2026-11-17 f-m-b87: verifier m-b87 (log 13500): litellm line again reports a prompt instruction and names the maintainer, and prepush-ci line again carries its 'must' rule and consequence (CI skips unchecked code), both lost in the m-b87 trim; reworded to fit the 250-word cap; statement unchanged
- 2026-11-17 b97: advisory-call-breaker-never-blocks (technique) attached from open-agent-harness; statement unchanged
- 2026-11-17 b98: refined with the METR inspect-agents repo study; statement unchanged
- 2026-11-17 b101: send-before-recording-delivery (technique) attached from the agent-orchestrator repo; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 f-b98: the METR inspect-agents Implementations line written (verifier b98, log 14243): the b98 refine had stored only a History line; statement unchanged
- 2026-11-17 b105: refined with the SlopCodeBench repo study; statement unchanged
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
- 2026-11-18 b141: unclear-criteria-pass-in-violation-rubric (technique) attached from the AgentRx repo study; statement unchanged
- 2026-11-18 b144: refined with the nirecom/agents repo; statement unchanged
- 2026-11-18 b149: refined with the pnpm repo study; statement unchanged
- 2026-11-18 f-b144: nirecom__agents line removed (verifier b144, log 19462): the declared-identity binding rule is stored as the technique bind-findings-only-on-declared-identity on this idea; one item may not be both
- 2026-11-18 m-b147: merge repair: an Implementations line an earlier verifier fix removed came back in the union merge; removed again; statement unchanged
- 2026-11-18 b156: Implementations line from the Happy repo study; statement unchanged
- 2026-11-19 b170: overlaps relation to the new idea validate-test-selection-against-full-suite (consolidation, partial); statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/9 (sources/owner/2026-11-26-walkthrough-verification-9-check-reliability.md); reviewer-accepted wording (review/verification-9-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/9 (review/verification-9-metadata-2026-11-26.json): relation why (to validate-test-selection-against-full-suite)
