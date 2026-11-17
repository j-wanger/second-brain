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
- notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md: on a public repo a push is publication, so CI reports a leak only after it is out; the hook is the only check before, and --no-verify skips it (unmeasured)
- notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md: one check at push covers every route a commit can take (-c, --author, amend, --no-verify commits) (unmeasured)
- notes/items/gh-anthropics-claude-code-action.md: probe comments buffered
- notes/items/code-claude-com-docs-en-remote-control.md: project settings can disable, never enable
- +19 more like these: notes/items/arxiv-org-abs-2611-06946.md; notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md (relaxed protection merged a broken PR; avoid); notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md (CI only detects); notes/items/gh-earendil-works-pi.md (in-process gate; avoid); notes/items/gh-awslabs-git-secrets.md (in-tree allowlist; avoid); notes/items/git-scm-com-docs-githooks.md (shared hooks dir a branch cannot disable); notes/items/gh-championswimmer-pi-subagent-manager.md (in-process tool policies; avoid); notes/items/gh-jkeskikangas-pi-verified-goal.md (verify runs agent-editable scripts; avoid); notes/items/arxiv-org-abs-2604-25850.md (verifier read-only to a self-editing agent); notes/items/arxiv-org-abs-2610-29869.md (typed-source approval only); notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md (grading area writable mid-run; avoid); notes/items/gh-perplexityai-space.md (startup containment checks gate work); notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (hard deny on approved reads pushed a script around it; avoid); notes/items/factory-ai-using-linters-to-direct-agents.md (inline-disable rules; avoid); notes/items/gh-capeofgoodcode-prepush-ci.md (skippable honor-marker trailer; avoid); notes/items/gh-devmortimer-pi-warden.md (inferred); notes/items/gh-mictx-spec-harness.md (one check per invariant just before the irreversible step, unmeasured); notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md (bot push bypasses status checks; avoid); notes/items/gh-twisted-towncrier.md (pre-commit hook never runs the check; avoid)
- notes/items/arxiv-org-abs-2611-01043.md: exact limits sit in a code guard between the agent's proposal and its action, since models keep rules only usually, and less so under pressure
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: a ' nocheck' line suffix lets the author of the scanned text, or any agent, skip the check; keep exemptions in reviewed config (avoid)
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: repo upload --no-verify skips every client-side check, so CI or the landing tool stays the real check (inferred)
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: reviewer rules are read from the base branch, never from the change under review, so a change cannot rewrite its own reviewer's rules
- notes/items/dev-to-rulestack-claudemd-rule-vs-pretooluse-hook-both-held-5-of-5-then-the-user.md: run completion checks in the launcher after the agent exits, not as agent-side hooks or prompt text; a checker crash counts as failure (inferred)
- notes/items/gh-betterleaks-betterleaks-issues-383.md: a scanner loading its config from the scanned folder lets scanned content set its own allowlist; run checker and config from a trusted checkout (the case to avoid)
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: pi-cowboy merges agent branches into the main checkout with no review or CI gate (the case to avoid)
- notes/items/gh-eunomia-bpf-actplane.md: tool-call guards see only a tool's arguments, so a git commit inside an earlier-written script passes; ActPlane holds rules over the whole process tree
- notes/items/gh-eunomia-bpf-actplane.md: only ActPlane's BPF-LSM hook blocks before an action; its fallback can only report or kill afterwards
- bound: notes/items/gh-eunomia-bpf-actplane.md: an OS-level guard stays bypassable: a custom git client evades name matching, and attaching late misses earlier history (unmeasured)
- notes/items/gh-evilmartians-lefthook.md: any git hook is skipped by push --no-verify, and lefthook adds LEFTHOOK=0, so a hook check stays advisory (unmeasured)
- notes/items/gh-evilmartians-lefthook.md: lefthook installs hooks through the common git dir so linked worktrees share one hook, and refuses when core.hooksPath is set (inferred)
- notes/items/gh-k9i-0-ccpocket.md: CC Pocket lets agents push to main without asking; risky changes get only a same-family reviewer subagent (the case to avoid, unmeasured)
- notes/items/gh-kornysietsma-tool-gate-hook.md: an agent CLI's built-in shell permission rules did not hold against chained commands such as a && b (the case to avoid; unmeasured)
- notes/items/gh-newren-git-filter-repo.md: a history rewriter refuses unless the repo looks like a fresh clone (one pack, one remote, clean tree, branches equal origin); --force overrides
- notes/items/gh-pre-commit-pre-commit.md: SKIP and --no-verify make local git hooks advisory, so the contract belongs in the launcher and CI (unmeasured)

- +2 more from lanes b39-b42 (listed without their own line): notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md (gate opens the PR anyway; avoid); notes/items/arxiv-org-abs-2604-04978.md
- notes/items/nx-dev-docs-concepts-sync-generators.md: a failed sync generator's message names the config line that disables it, inviting an agent to switch the check off (the case to avoid, unmeasured)
- notes/items/pydevtools-com-handbook-how-to-how-to-stop-ai-agents-from-bypassing-pre-commit-h.md: instructions, permission denies and tool hooks only reduce an agent's attempts to skip checks; a required check on merge enforces the result (unmeasured)
- notes/items/pydevtools-com-handbook-how-to-how-to-stop-ai-agents-from-bypassing-pre-commit-h.md: agents can skip git hooks by --no-verify, -n, SKIP, core.hooksPath, absolute git paths, aliases, scripts or MCP commit tools, so command-pattern denies miss cases (unmeasured)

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
- 2026-11-16 b42: refined with the permission-gate stress test; statement unchanged; every state-changing channel must pass the guard
- 2026-11-16 f-m-b35: andymadge and aident entries unfolded back to full lines, rewritten from their notes (verifier m-b35, log 5381: --no-verify skips it; the push check covers every route); claude-code-action and remote-control entries written out as full lines with glosses unchanged so the counted line sits past the first 8; count +23 to +19; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 5 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: evidence attached from the merge-gate case study; statement unchanged
- 2026-11-16 b43: refined with Dependable Agents Need Hard and Fuzzy Rules; models-breached-rules-guard-held, exhaustive-guard-conformance-test and guard-misread-rule-edge (evidence-, a limit the statement does not deny) attached; statement unchanged
- 2026-11-16 b43: refined with ChromiumOS repohooks; scan-commit-metadata-too attached; statement unchanged
- 2026-11-16 b43: refined with the Claude Code team's code review post; statement unchanged
- 2026-11-16 b44: refined with the rulestack rule vs hook post; push-deny-rule-missed-spellings (evidence+) attached; statement unchanged
- 2026-11-16 b44: refined with betterleaks issue 383; statement unchanged
- 2026-11-16 b45: Implementations line from the pi-cowboy study; statement unchanged
- 2026-11-16 b45: Implementations line from the ActPlane study (tool-layer gap)
- 2026-11-16 b45: Implementations line from the ActPlane study (pre-action hook)
- 2026-11-16 b45: bound from the ActPlane study; statement unchanged
- 2026-11-16 b45: Implementations line from the lefthook study (skippable hook)
- 2026-11-16 b45: Implementations line from the lefthook study (common-dir install)
- 2026-11-16 b45: Implementations line from the CC Pocket study; statement unchanged
- 2026-11-16 b46: refined with tool-gate-hook; installer-never-replaces-foreign-hook (technique, agentsview) attached earlier in b46; statement unchanged
- 2026-11-16 b46: refined with git-filter-repo; scan-every-identity-surface (technique) attached; statement unchanged
- 2026-11-16 b46: refined with pre-commit; statement unchanged
- 2026-11-16 f-b39: Sentry Knip entry removed (verifier b39, log 5435): the quoted reasoning is the note author's about a public repo, held as a a project applies line; statement unchanged
- 2026-11-16 f-b39: refined with Nx sync generators, moved from the dropped technique keep-disable-hint-out-of-agent-text (verifier b39, log 5543); statement unchanged
- 2026-11-16 f-b40: entry from public-inbox-org-readme-html removed (verifier b40, log 5727): public-inbox runs no check before publishing; the private-from-first-commit point is the note's plan, held as an applies line; statement unchanged
- 2026-11-16 f-b41: alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude entry marked the case to avoid (verifier b41, log 5565); statement unchanged
- 2026-11-16 b48: refined with the pydevtools pre-commit bypass guide; statement unchanged
- 2026-11-16 b48: refined with the pydevtools pre-commit bypass guide (skip routes); statement unchanged
