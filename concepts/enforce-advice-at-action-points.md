---
name: "Advice must be checked where it applies, not just held in context"
aliases: [access-compliance gap, corrections as checks, runtime enforcement]
kind: principle
parent: null
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: checks-judged-by-action, type: supports, why: "this judges whether a placed check gets acted on"}
  - {to: separate-retrieval-from-use, type: supports, why: the gap between having a rule and obeying it is the use half}
  - {to: feedback-names-the-failure, type: supports, why: a failed check returns the broken rule for repair}
---
An agent that has a correction in memory or prompt often repeats the mistake. Attach the advice to the moments it applies (before an action, on an artifact, at delivery) as a check that can send work back.

## Implementations
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce compiles user corrections into scoped rules with checks at pre_action, artifact and delivery, and caps repair at three rounds
- bound: notes/items/arxiv-org-abs-2607-10608.md: a generic 'verify memory before acting' warning cut help and harm about equally; the check must be specific to the advice
- notes/items/gh-clirimajeti-agent-rules-bench.md: a coding rule becomes a lint check run after each edit and at stop, feeding findings back as the tool result
- notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md: a context rule forbidding the account email relies on compliance; the control moves to a check at the Git boundary (unmeasured)
- +34 more like these: notes/items/geminicli-com-docs-hooks-reference.md; notes/items/arxiv-org-abs-2607-28815.md; notes/items/arxiv-org-abs-2603-03800.md (finish-call check); notes/items/gh-binwiederhier-ntfy.md (acting tools send pushes); notes/items/sourcegraph-com-blog-large-scale-code-changes.md (backsliding check); notes/items/gh-dagoste-squadra.md (refuses stale-hash reviews); notes/items/git-scm-com-docs-githooks.md; notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md; notes/items/gh-awslabs-git-secrets.md; notes/items/gh-evilmartians-lefthook-issues-1612.md (push hook); notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md (tool picks try-jobs); notes/items/gh-kensuh-open-agent-harness.md (repeat-finding stop); notes/items/gh-blader-taskmaster.md (stop hook); notes/items/arxiv-org-abs-2606-30306.md (repeat-fix gate); notes/items/gh-smixs-code-quality.md (tamper flag at the event); notes/items/gh-tintinweb-pi-subagents.md (steering after tool calls); notes/items/arxiv-org-abs-2610-35992.md (timing audit); notes/items/gh-jsdom-jsdom.md (prompt-text list; avoid); notes/items/gh-metr-task-standard.md; notes/items/gh-openai-symphony.md (prompt-only rules; avoid); notes/items/arxiv-org-abs-2610-11858.md (unmeasured); notes/items/gh-trailofbits-skills-tree-main-plugins-mutation-testing.md (prompt-text reject list; avoid); notes/items/docs-claude-com-en-docs-claude-code-memory.md; notes/items/abseil-io-resources-swe-book-html-ch22-html.md; notes/items/arxiv-org-abs-2608-04828.md (must-hold rules in hooks); notes/items/arxiv-org-abs-2608-23550.md (write-only rule files); notes/items/arxiv-org-abs-2609-00006.md (tool_call veto); notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md (pre-push hook replaces reminder); notes/items/gh-bretfisher-agent-concurrency.md (trigger-scoped lines: before changing X, read Y; unmeasured); notes/items/arxiv-org-abs-2611-09802.md (agreements moved into a tool); notes/items/cursor-com-blog-self-driving-codebases.md (hard constraints over reminders, unmeasured); notes/items/docs-openclaw-ai-help-testing-writing-tests.md (prose-only test gate; avoid); notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md; notes/items/factory-ai-using-linters-to-direct-agents.md
- bound: notes/items/gh-factory-ai-eslint-plugin.md: per-file lint cannot hold repo-wide invariants (unmeasured)
- +34 more like these: notes/items/geminicli-com-docs-hooks-reference.md; notes/items/arxiv-org-abs-2607-28815.md; notes/items/arxiv-org-abs-2603-03800.md (finish-call check); notes/items/gh-binwiederhier-ntfy.md (acting tools send pushes); notes/items/sourcegraph-com-blog-large-scale-code-changes.md (backsliding check); notes/items/gh-dagoste-squadra.md (refuses stale-hash reviews); notes/items/git-scm-com-docs-githooks.md; notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md; notes/items/gh-awslabs-git-secrets.md; notes/items/gh-evilmartians-lefthook-issues-1612.md (push hook); notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md (tool picks try-jobs); notes/items/gh-kensuh-open-agent-harness.md; notes/items/gh-blader-taskmaster.md (stop hook); notes/items/arxiv-org-abs-2606-30306.md (repeat-fix gate); notes/items/gh-smixs-code-quality.md; notes/items/gh-tintinweb-pi-subagents.md (steering after tool calls); notes/items/arxiv-org-abs-2610-35992.md (timing audit); notes/items/gh-jsdom-jsdom.md (prompt-text list; avoid); notes/items/gh-metr-task-standard.md; notes/items/gh-openai-symphony.md (prompt-only rules; avoid); notes/items/arxiv-org-abs-2610-11858.md (unmeasured); notes/items/gh-trailofbits-skills-tree-main-plugins-mutation-testing.md (prompt-text reject list; avoid); notes/items/docs-claude-com-en-docs-claude-code-memory.md; notes/items/abseil-io-resources-swe-book-html-ch22-html.md; notes/items/arxiv-org-abs-2608-04828.md (hooks, not skills); notes/items/arxiv-org-abs-2608-23550.md (write-only rule files); notes/items/arxiv-org-abs-2609-00006.md (tool_call veto hook); notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md (hook replaces reminder); notes/items/gh-bretfisher-agent-concurrency.md (trigger-scoped lines, unmeasured); notes/items/arxiv-org-abs-2611-09802.md (agreements moved into a tool); notes/items/cursor-com-blog-self-driving-codebases.md (hard constraints over reminders, unmeasured); notes/items/gh-capeofgoodcode-prepush-ci.md; notes/items/gh-eqtylab-cupcake.md; notes/items/gh-factory-ai-eslint-plugin.md
- +32 more like these: notes/items/geminicli-com-docs-hooks-reference.md; notes/items/arxiv-org-abs-2607-28815.md; notes/items/arxiv-org-abs-2603-03800.md (finish-call check); notes/items/gh-binwiederhier-ntfy.md (acting tools send pushes); notes/items/sourcegraph-com-blog-large-scale-code-changes.md (backsliding check); notes/items/gh-dagoste-squadra.md (refuses stale-hash reviews); notes/items/git-scm-com-docs-githooks.md; notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md; notes/items/gh-awslabs-git-secrets.md; notes/items/gh-evilmartians-lefthook-issues-1612.md (push hook); notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md (tool picks try-jobs); notes/items/gh-kensuh-open-agent-harness.md (repeat-finding stop); notes/items/gh-blader-taskmaster.md (stop hook); notes/items/arxiv-org-abs-2606-30306.md (repeat-fix gate); notes/items/gh-smixs-code-quality.md (tamper flag at the event); notes/items/gh-tintinweb-pi-subagents.md (steering after tool calls); notes/items/arxiv-org-abs-2610-35992.md (timing audit); notes/items/gh-jsdom-jsdom.md (prompt-text list; avoid); notes/items/gh-metr-task-standard.md; notes/items/gh-openai-symphony.md (prompt-only rules; avoid); notes/items/arxiv-org-abs-2610-11858.md (unmeasured); notes/items/gh-trailofbits-skills-tree-main-plugins-mutation-testing.md (prompt-text reject list; avoid); notes/items/docs-claude-com-en-docs-claude-code-memory.md; notes/items/abseil-io-resources-swe-book-html-ch22-html.md; notes/items/arxiv-org-abs-2608-04828.md (must-hold rules in hooks, not skills); notes/items/arxiv-org-abs-2608-23550.md (write-only rule files); notes/items/arxiv-org-abs-2609-00006.md (tool_call veto hook); notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md (pre-push hook replaces the reminder, unmeasured); notes/items/gh-bretfisher-agent-concurrency.md (trigger-scoped lines: before changing X, read Y; unmeasured); notes/items/arxiv-org-abs-2611-09802.md (agreements moved into a tool); notes/items/cursor-com-blog-self-driving-codebases.md (hard constraints over reminders, unmeasured); notes/items/gh-strictdoc-project-strictdoc.md (avoid)
- +30 more like these: notes/items/geminicli-com-docs-hooks-reference.md; notes/items/arxiv-org-abs-2607-28815.md; notes/items/arxiv-org-abs-2603-03800.md (finish-call check); notes/items/gh-binwiederhier-ntfy.md (acting tools send pushes); notes/items/sourcegraph-com-blog-large-scale-code-changes.md (backsliding check); notes/items/gh-dagoste-squadra.md (refuses stale-hash reviews); notes/items/git-scm-com-docs-githooks.md; notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md; notes/items/gh-awslabs-git-secrets.md; notes/items/gh-evilmartians-lefthook-issues-1612.md (push hook); notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md (tool picks try-jobs); notes/items/gh-kensuh-open-agent-harness.md (repeat-finding stop); notes/items/gh-blader-taskmaster.md (stop hook); notes/items/arxiv-org-abs-2606-30306.md (repeat-fix gate); notes/items/gh-smixs-code-quality.md (tamper flag at the event); notes/items/gh-tintinweb-pi-subagents.md (steering after tool calls); notes/items/arxiv-org-abs-2610-35992.md (timing audit); notes/items/gh-jsdom-jsdom.md (prompt-text list; avoid); notes/items/gh-metr-task-standard.md; notes/items/gh-openai-symphony.md (prompt-only rules; avoid); notes/items/arxiv-org-abs-2610-11858.md (unmeasured); notes/items/gh-trailofbits-skills-tree-main-plugins-mutation-testing.md (prompt-text reject list; avoid); notes/items/docs-claude-com-en-docs-claude-code-memory.md; notes/items/abseil-io-resources-swe-book-html-ch22-html.md; notes/items/arxiv-org-abs-2608-04828.md (must-hold rules in hooks, not skills); notes/items/arxiv-org-abs-2608-23550.md (write-only rule files); notes/items/arxiv-org-abs-2609-00006.md (tool_call veto hook); notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md (pre-push hook replaces the reminder, unmeasured); notes/items/gh-bretfisher-agent-concurrency.md (AGENTS.md uses trigger-scoped lines: before changing X, read Y; unmeasured); notes/items/arxiv-org-abs-2611-09802.md (agreements moved into a tool)

## History
- 2026-11-15 b3: created from TellOnce as the general case of pre-action-checklist (both find advice as stored text weak and advice applied at the point of action strong)
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged; a code-only check at the action point
- 2026-11-15 b3: bounded with the Compliance Trap; statement unchanged; a blanket verify instruction is not a check
- 2026-11-16 s2: hub review v2 applied (signed off): hub repeated-mistakes
- 2026-11-16 b5: refined with agent-rules-bench; statement unchanged; the check is a linter on each edit and at stop
- 2026-11-16 b7: refined with the Git hook frameworks comparison; statement unchanged; guard-the-boundary-out-of-reach placed as child
- 2026-11-16 b7: refined with the Aident post; statement unchanged; allowlisted-commit-identity attached
- 2026-11-16 b7: restraint-rules-ignored (evidence-), named-clause-feedback-lifts-compliance and policy-file-rarely-opened attached (RepoComplianceBench); statement unchanged
- 2026-11-16 b7: refined with the githooks reference; statement unchanged
- 2026-11-16 b8: refined with agent-concurrency; statement unchanged
- 2026-11-16 b8: refined with the ggshield pre-push reference; statement unchanged
- 2026-11-16 b9: refined with the git-secrets note; statement unchanged
- 2026-11-16 b9: refined with lefthook #1612; statement unchanged
- 2026-11-16 b9: refined with open-agent-harness; statement unchanged; stop-hook-gate-with-release attached
- 2026-11-16 b9: githooks reference line folded into the count for room; statement unchanged
- 2026-11-16 b9: refined with the rustc-dev-guide CI page; statement unchanged
- 2026-11-16 f-b8: Squadra line moved here from guard-the-boundary-out-of-reach (verifier b8: a check at delivery that can send work back); statement unchanged
- 2026-11-16 b10: recurring-class-scan-replayed (evidence+) attached from the Node batch-file spawning docs; statement unchanged
- 2026-11-16 f-b9: rustc-dev-guide tail entry regrouped under its own note (verifier b9: the source never says a push hook replaces a scan step; it says a remembered local run or try-job line should be decided by the launching tool); statement unchanged
- 2026-11-16 b11: off-workflow-findings-unacted, survivor-effect-at-check-time (evidence+), place-checks-by-false-positive-bar and fix-backlog-before-blocking (techniques) attached from the Google static analysis study; supports relation from checks-judged-by-action; statement unchanged
- 2026-11-16 b11: anti-slop-prompt-shifted-level-not-slope attached; statement unchanged
- 2026-11-16 b11: scope-judge-vetoed-then-dropped (evidence-) and repo-activated-verify-tool (technique) attached from Spotify; statement unchanged
- 2026-11-16 b12: refined with Sourcegraph's large-scale changes post (Google's review-time backsliding check); statement unchanged
- 2026-11-16 b12: contract-tests-held-every-constraint (evidence+) and restatement-and-monitor-barely-help (evidence-) attached from DriftBench; statement unchanged
- 2026-11-16 b12: refined with ntfy; statement unchanged
- 2026-11-16 b13: refined with the rubric-supervised critic paper; statement unchanged (counted line)
- 2026-11-16 b13: refined with ECLoop (counted line); evidence-gate-raised-resolve, gate-beat-guidance-and-prose (evidence+) and audited-fallback-after-holds (technique) attached; statement unchanged
- 2026-11-16 b13: refined with the Gemini CLI hooks reference (counted line); statement unchanged
- 2026-11-16 b14: refined with Taskmaster (counted line); statement unchanged
- 2026-11-16 b14: ProjectMem line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: stop-gate-fires-on-questions (evidence-) attached from claudekit; statement unchanged
- 2026-11-16 b14: many-loaded-conventions-prose-near-rules (evidence-) and in-session-loop-removal-raised-breaks (evidence+) attached from codemyrules; statement unchanged
- 2026-11-16 b14: submission-checks-as-tool-output (technique) attached from the ExecCritic repo; statement unchanged
- 2026-11-16 b14: cadence-diff-reviewer (technique) attached from pi-subagents; statement unchanged
- 2026-11-16 b14: three-outcome-tool-guardrail (technique) attached from the OpenAI Agents SDK; statement unchanged
- 2026-11-16 f-b13: blocker-monitor-ticket-template (technique) attached from ImpasseBench, moved from limits-outside-the-agent (verifier b13); statement unchanged
- 2026-11-16 b15: refined with smixs/code-quality (counted line); blader gloss shortened for room; statement unchanged
- 2026-11-16 b15: review-turn-at-submit (technique) attached from the SWE-agent review_on_submit_m study; statement unchanged
- 2026-11-16 b15: handoff-checks-for-any-agent (technique) attached from GitHub's Copilot validation changelog; statement unchanged
- 2026-11-16 b15: one-item-per-loop-back-pressure (technique) attached from Ronacher's The Coming Loop; statement unchanged
- 2026-11-16 b16: prompt-ban-did-not-stop-duplicates (evidence+) attached from the LLM-versus-rule mutation study; statement unchanged
- 2026-11-16 b16: fixed-reproduce-step-overfit-less (evidence+) attached from the program-repair agent trajectory study; statement unchanged
- 2026-11-16 f-b15: refined with tintinweb/pi-subagents (counted line), moved from feedback-names-the-failure (verifier b15: delivery right after an event, the steer-gate pairing being the note's proposal); statement unchanged
- 2026-11-16 f-b15: several counted-line glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b18: long-policy-compliance-low (evidence+) attached from HANDBOOK.md; statement unchanged
- 2026-11-16 b19: refined with the guidance-timing audit (counted line; two tail glosses shortened for room); editor-only-gate-missed-changes (evidence+) attached; statement unchanged
- 2026-11-16 b20: fact-forcing-gate-unconfirmed (evidence-) attached from ECC; statement unchanged
- 2026-11-16 f-b19: editor-only-gate-missed-changes changed from evidence+ to evidence- (verifier b19: a tool-name action point misses other write routes); statement unchanged
- 2026-11-16 f-b20: fact-forcing-gate-unconfirmed (evidence-) detached (verifier b20: an underpowered, unconfirmed gain is no verdict against the idea); statement unchanged
- 2026-11-16 b22: refined with jsdom (counted line); statement unchanged
- 2026-11-16 b22: refined with the METR Task Standard (counted line); one gloss shortened for room; statement unchanged
- 2026-11-16 b22: refined with Symphony (counted line); statement unchanged
- 2026-11-16 f-b22: jsdom counted-line entry marked as the case to avoid (verifier b22, log 2692: a correction held as prompt text is the weak form, not a realization); statement unchanged
- 2026-11-16 f-b22: Symphony counted-line entry marked avoid (verifier b22, log 2809: prompt-only process rules are the case to avoid); statement unchanged
- 2026-11-16 f-b22: other Implementations glosses tightened to fit the body cap after the verifier b22 marks; no source dropped; statement unchanged
- 2026-11-16 b27: refined with SkillMorph (counted line; one gloss shortened for room); statement unchanged
- 2026-11-16 b28: unenforced-test-convention-partial (evidence+) attached; statement unchanged
- 2026-11-16 b29: refined with the Trail of Bits mutation-testing skill (counted line; three glosses shortened for room); statement unchanged
- 2026-11-16 b30: precondition-error-ignored (evidence-) attached from Skill or Skip; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: refined with the Claude Code memory docs (counted line); statement unchanged
- 2026-11-16 b31: cheapest-component-ladder (technique) attached from the Harness2 repo; statement unchanged
- 2026-11-16 b31: one-trigger-one-action-rules (technique) attached from the Agentic Context Engine repo; statement unchanged
- 2026-11-16 b32: refined with the Google SWE book ch. 22 (counted line); flag-new-uses-of-removed (technique) attached; statement unchanged
- 2026-11-16 b33: refined with Skill-Use (counted line; four tail glosses shortened for room); read-skills-third-of-steps-skipped is the evidence; statement unchanged
- 2026-11-16 b33: refined with When Do Not Is Not Deny (counted line, short gloss for room); few-written-rules-have-built-in-control attached; statement unchanged
- 2026-11-16 b33: refined with the Harness Engineering source study (counted line, also its tool_call veto hook; two tail glosses cut for room); statement unchanged
- 2026-11-16 b34: Implementations line from the stale instruction files study (counted in the overflow); statement unchanged
- 2026-11-16 b34: Implementations line from the self-driving codebases post (counted in the overflow); statement unchanged
- 2026-11-16 f-b29: Trail of Bits mutation-testing skill counted entry marked the case to avoid (verifier b29, log 3702): a reject-list of wrong arguments held as prompt text is the weak form this idea warns against; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: refined with OpenClaw's test-writing guide (counted line); two glosses shortened for room; statement unchanged
- 2026-11-16 b35: refined with the Evil Martians agent-hooks post (counted line); statement unchanged
- 2026-11-16 b35: refined with Factory's linters post (counted line); one-rule-set-every-trigger and rule-development-cycle (technique) attached; statement unchanged
- 2026-11-16 b36: refined with prepush-ci (counted line); statement unchanged
- 2026-11-16 b36: edit-time-guard-no-gain-over-prose (evidence-) attached from pi-warden; statement unchanged
- 2026-11-16 b36: refined with Cupcake (counted line, two instances; two older glosses shortened for room, wording only); statement unchanged
- 2026-11-16 b36: refined with Factory's lint plugin (counted line) and bounded (per-file lint cannot hold repo-wide invariants); three older glosses shortened for room, wording only; statement unchanged
- 2026-11-16 b38: tool-output-names-next-action (technique) attached from shepherd-pr; statement unchanged
- 2026-11-16 b38: evidence or technique attached from mu (see b38 log); statement unchanged
- 2026-11-16 b38: refined with StrictDoc (counted line); statement unchanged
- 2026-11-16 f-b31: bretfisher counted-entry gloss restored to its pre-b31 wording (verifier b31, log 4033: the b31 refine rewrote another source's gloss without logging it); statement unchanged
- 2026-11-16 f-b34: self-driving codebases counted entry removed (verifier b34, log 4618): wording prompt text as hard constraints and numeric ranges keeps it text; it is not advice attached as a check at the moment of action; statement unchanged
