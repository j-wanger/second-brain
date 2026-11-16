---
name: Guard an irreversible action before it, out of the actor's reach
aliases: [unskippable guard, publication boundary check, advisory vs enforced check]
kind: principle
parent: enforce-advice-at-action-points
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: agent-changes-what-steers-it, role: also}
relations:
  - {to: fixed-boundary-over-approvals, type: overlaps, why: "shared: the limit sits where the agent cannot switch it off; differs: that one replaces per-action checks with a boundary"}
  - {to: limits-outside-the-agent, type: overlaps, why: "shared: the control sits where the agent cannot change it; differs: that one covers budget and stop for self-scheduling agents, this one any guard on an irreversible action"}
---
Applied to irreversible actions such as publishing: the check runs before the action and where the actor cannot skip or switch it off. A skippable check is only advisory; a check after the action only reports the damage.

## Implementations
- bound: notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md: a branch made before the hook landed silently runs no hook (inferred)
- notes/items/docs-github-com-en-code-security-how-tos-secure-your-secrets-prevent-future-leak.md: push protection scans on the receiving server, so the client's --no-verify cannot skip it (unmeasured)
- notes/items/docs-github-com-en-code-security-how-tos-secure-your-secrets-prevent-future-leak.md: a browser-controlling agent could click the bypass, so a blocked push goes to the owner (unmeasured)
- bound: notes/items/docs-github-com-en-code-security-how-tos-secure-your-secrets-prevent-future-leak.md: a guard that is a repository setting silently disappears if the setting is turned off
- +24 more like these: notes/items/arxiv-org-abs-2611-06946.md; notes/items/gh-anthropics-claude-code-action.md (probe comments buffered); notes/items/code-claude-com-docs-en-remote-control.md (project settings can disable, never enable); notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md (relaxed protection merged a broken PR; avoid); notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md (CI only detects); notes/items/gh-earendil-works-pi.md (in-process gate; avoid); notes/items/gh-awslabs-git-secrets.md (in-tree allowlist; avoid); notes/items/git-scm-com-docs-githooks.md (shared hooks dir a branch cannot disable); notes/items/gh-championswimmer-pi-subagent-manager.md (in-process tool policies; avoid); notes/items/gh-jkeskikangas-pi-verified-goal.md (verify runs agent-editable scripts; avoid); notes/items/arxiv-org-abs-2604-25850.md (verifier read-only to a self-editing agent); notes/items/arxiv-org-abs-2610-29869.md (typed-source approval only); notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md (grading area writable mid-run; avoid); notes/items/gh-perplexityai-space.md (startup containment checks gate work); notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (hard deny on approved reads pushed a script around it; avoid); notes/items/factory-ai-using-linters-to-direct-agents.md (inline-disable rules; avoid); notes/items/gh-capeofgoodcode-prepush-ci.md (skippable honor-marker trailer; avoid); notes/items/gh-devmortimer-pi-warden.md (inferred); notes/items/gh-mictx-spec-harness.md (one check per invariant just before the irreversible step, unmeasured); notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md (bot push bypasses status checks; avoid); notes/items/gh-twisted-towncrier.md (pre-commit hook never runs the check; avoid); notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md (one check at push, unmeasured); notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md (CI after publication, hook skippable, unmeasured); notes/items/gitnation-com-contents-dead-code-shouldnt-exist-how-we-removed-28k-lines-of-code.md
- +24 more like these: notes/items/arxiv-org-abs-2611-06946.md; notes/items/gh-anthropics-claude-code-action.md (probe comments buffered); notes/items/code-claude-com-docs-en-remote-control.md (project settings can disable, never enable); notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md (relaxed protection merged a broken PR; avoid); notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md (CI only detects); notes/items/gh-earendil-works-pi.md (in-process gate; avoid); notes/items/gh-awslabs-git-secrets.md (in-tree allowlist; avoid); notes/items/git-scm-com-docs-githooks.md (shared hooks dir a branch cannot disable); notes/items/gh-championswimmer-pi-subagent-manager.md (in-process tool policies; avoid); notes/items/gh-jkeskikangas-pi-verified-goal.md (verify runs agent-editable scripts; avoid); notes/items/arxiv-org-abs-2604-25850.md (verifier read-only to a self-editing agent); notes/items/arxiv-org-abs-2610-29869.md (typed-source approval only); notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md (grading area writable mid-run; avoid); notes/items/gh-perplexityai-space.md (startup containment checks gate work); notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (hard deny on approved reads pushed a script around it; avoid); notes/items/factory-ai-using-linters-to-direct-agents.md (inline-disable rules; avoid); notes/items/gh-capeofgoodcode-prepush-ci.md (skippable honor-marker trailer; avoid); notes/items/gh-devmortimer-pi-warden.md (inferred); notes/items/gh-mictx-spec-harness.md (one check per invariant just before the irreversible step, unmeasured); notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md (bot push bypasses status checks; avoid); notes/items/gh-twisted-towncrier.md (pre-commit hook never runs the check; avoid); notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md (one check at push, unmeasured); notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md (CI after publication, hook skippable, unmeasured); notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md
- +24 more like these: notes/items/arxiv-org-abs-2611-06946.md; notes/items/gh-anthropics-claude-code-action.md (probe comments buffered); notes/items/code-claude-com-docs-en-remote-control.md (project settings can disable, never enable); notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md (relaxed protection merged a broken PR; avoid); notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md (CI only detects); notes/items/gh-earendil-works-pi.md (in-process gate; avoid); notes/items/gh-awslabs-git-secrets.md (in-tree allowlist; avoid); notes/items/git-scm-com-docs-githooks.md (shared hooks dir a branch cannot disable); notes/items/gh-championswimmer-pi-subagent-manager.md (in-process tool policies; avoid); notes/items/gh-jkeskikangas-pi-verified-goal.md (verify runs agent-editable scripts; avoid); notes/items/arxiv-org-abs-2604-25850.md (verifier read-only to a self-editing agent); notes/items/arxiv-org-abs-2610-29869.md (typed-source approval only); notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md (grading area writable mid-run; avoid); notes/items/gh-perplexityai-space.md (startup containment checks gate work); notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (hard deny on approved reads pushed a script around it; avoid); notes/items/factory-ai-using-linters-to-direct-agents.md (inline-disable rules; avoid); notes/items/gh-capeofgoodcode-prepush-ci.md (skippable honor-marker trailer; avoid); notes/items/gh-devmortimer-pi-warden.md (inferred); notes/items/gh-mictx-spec-harness.md (one check per invariant just before the irreversible step, unmeasured); notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md (bot push bypasses status checks; avoid); notes/items/gh-twisted-towncrier.md (pre-commit hook never runs the check; avoid); notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md (one check at push, unmeasured); notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md (CI after publication, hook skippable, unmeasured); notes/items/public-inbox-org-readme-html.md

## History
- 2026-11-16 b7: created from the Git hook frameworks comparison as a child of enforce-advice-at-action-points (adds: before an irreversible action and out of the actor's reach); no hub's problem fits (closest agent-changes-what-steers-it); proposal agent-oversteps-its-limits; pre-push-range-scan attached
- 2026-11-16 b7: refined with GitHub push protection docs; statement unchanged; server-side enforcement as the positive case
- 2026-11-16 b7: refined with GitHub push protection docs; statement unchanged; a bypass within the agent's reach
- 2026-11-16 b7: bounded with GitHub push protection docs; statement unchanged; server-scan-coverage-gaps (evidence-) and visible-bypass attached
- 2026-11-16 b7: refined with the Aident post; statement unchanged; guard-blind-to-metadata (evidence-) attached
- 2026-11-16 b7: refined with the Aident post; statement unchanged; an irreversible act goes to the owner
- 2026-11-16 b7: refined with the githooks reference; statement unchanged; local-hook-is-skippable attached
- 2026-11-16 b8: refined with Squadra; statement unchanged
- 2026-11-16 b8: refined with the ggshield pre-push reference; statement unchanged; guard-fails-closed placed as child, prepush-guard-fails-open (evidence-) and hook-install-doctor attached
2026-11-16 f-b7: refined with the pi coding agent note (miss found by verifier b7); statement unchanged; a gate inside the actor's process
- 2026-11-16 f-b7: primary hub moved to agent-oversteps-its-limits (promoted f-b7, verifier b7); old primary agent-changes-what-steers-it kept as also; former also repeated-mistakes dropped (at most one also)
- 2026-11-16 b9: bounded with the GitHub email push-block note; statement unchanged; email-push-block-tip-only (evidence-) attached
- 2026-11-16 b9: refined with the git-secrets note; statement unchanged; worktree-hook-never-runs attached
- 2026-11-16 b9: prepush-reads-head-not-pushed-refs (evidence-) and per-commit-walk-not-net-diff (technique) attached from lefthook #1612; statement unchanged
- 2026-11-16 f-b8: Squadra line moved to enforce-advice-at-action-points (verifier b8: closing a task in a local registry is not an irreversible action); statement unchanged
- 2026-11-16 b10: malware-drove-installed-agent-clis (evidence+) attached; statement unchanged
- 2026-11-16 b11: refined with The Test Suite Was the Incident; statement unchanged
- 2026-11-16 b11: verify-at-stop-before-pr (technique) attached; statement unchanged
- 2026-11-16 b12: layer-scanners-with-disjoint-coverage (technique) attached; statement unchanged
- 2026-11-16 b12: refined with the Remote Control docs; statement unchanged
- 2026-11-16 b13: unsafe-acts-follow-blocking-evidence (evidence+) attached from ImpasseBench; statement unchanged
- 2026-11-16 b14: refined with pi-subagent-manager (counted line); githooks line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: guard-check-config-edits (technique) attached from codemyrules; statement unchanged
- 2026-11-16 b14: refined with pi-verified-goal (counted line); the second Aident line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b15: overlaps relation to the new idea fixed-boundary-over-approvals; statement unchanged
- 2026-11-16 f-b17: refined with Agentic Harness Engineering, moved from keep-detectors-out-of-the-objective (verifier b17: the grader and tracer sit out of the agent's write reach); statement unchanged
- 2026-11-16 f-b17: other Implementations glosses shortened for room (some detail cut); statement unchanged
- 2026-11-16 b19: refined with Compaction Laundering (counted line); three tail glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b20: freeze-the-evolvable-surface (technique) attached from the continual harness-evolution paper; statement unchanged
- 2026-11-16 b20: test-hook-faked-perfect-score (evidence+) attached from Epoch AI's SWE-bench Verified review; statement unchanged
- 2026-11-16 b20: refined with the Claude Code GitHub Action; statement unchanged
- 2026-11-16 b22: protected-regions-in-evolved-text (technique) attached from SkillOpt; statement unchanged
- 2026-11-16 b22: refined with lgtm-agent-eval-harness (counted line); statement unchanged
- 2026-11-16 b22: mount-allowlist-outside-agent-reach (technique) attached from a personal chat-agent repo; statement unchanged
- 2026-11-16 b22: workspace-path-invariants (technique) attached from Symphony; statement unchanged
- 2026-11-16 b22: refuse-symlinked-mount-roots (technique) attached from OpenHands; statement unchanged
- 2026-11-16 b23: refined with SPACE (counted line); two glosses shortened for room; statement unchanged
- 2026-11-16 b23: staged-activation-with-repair-base (technique) attached from Proteus; statement unchanged
- 2026-11-16 b23: check-edit-boundary-on-real-diff (technique) attached from RSIHub; statement unchanged
- 2026-11-16 f-b22: lgtm-agent-eval-harness counted-line entry marked as the case to avoid (verifier b22, log 2769); statement unchanged
- 2026-11-16 f-b22: other Implementations glosses tightened to fit the body cap after the verifier b22 marks; no source dropped; statement unchanged
- 2026-11-16 b24: guarded-process-tree-kill (technique) attached from Prospero; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 14 lines counted
- 2026-11-16 b27: refined with evalmut; statement unchanged
- 2026-11-16 b28: refuse-out-of-bounds-written-test (technique) attached; statement unchanged
- 2026-11-16 b30: network-block-held-hook-ignored (evidence+) attached from TokenEconomizer; statement unchanged
- 2026-11-16 b31: view-before-patch-guard (technique) attached from Hermes Agent; statement unchanged
- 2026-11-16 b32: retrain-behind-assertion (technique) attached from Predictive Test Selection; statement unchanged
- 2026-11-16 b34: Implementations line from the software-factory boundary study (counted in the overflow); statement unchanged
- 2026-11-16 f-b27: evalmut counted line moved to independent-verifier (verifier b27, log 3533): a verdict channel the graded agent can write is the maker controlling the checker, not an irreversible boundary; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: refined with the PreToolUse secret-hook post (counted line); text-guard-routed-by-scripts (evidence+) attached; statement unchanged
- 2026-11-16 b35: refined with Factory's linters post (counted line); statement unchanged
- 2026-11-16 b36: refined with prepush-ci (counted line); statement unchanged
- 2026-11-16 b36: refined with pi-warden (counted line; prepush-ci gloss shortened for room, wording only); exemption-reads-real-state (technique) attached; statement unchanged
- 2026-11-16 b36: process-identity-before-signal (technique) attached from psutil; statement unchanged
- 2026-11-16 b36: scan-whole-changed-files (technique) attached from gitleaks #2218; statement unchanged
- 2026-11-16 b37: refined with spec-harness (counted line); hook-pins-checker-path (technique) attached; statement unchanged
- 2026-11-16 b38: refined with protobuf's post-merge regeneration script (counted line); statement unchanged
- 2026-11-16 b38: refined with the towncrier study (counted line); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: reject-edit-raising-parse-errors and scope-fixer-edits-by-file-class (technique) attached from the Piranha study; statement unchanged
- 2026-11-16 b39: refined with the Sentry dead-code talk (counted line); statement unchanged
- 2026-11-16 b41: refined with the Orca reviewer-gates post; statement unchanged
- 2026-11-16 b40: refined with public-inbox (counted line); statement unchanged
