---
name: "Grade by evidence in the world, not the agent's words"
aliases: [side-effect grading, evidence-first judge]
kind: process
parent: independent-verifier
io: {input: a finished run and its environment, operation: "check external side effects first, then command strings, then phrase matching as a last fallback", output: "pass, fail or unclear"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: select-changes-with-the-deployed-agent, type: supports, why: running a change with the deployed agent is world evidence; a judge reading the log is a report}
  - {to: grader-surfaces-uncertainty, type: supports, why: what the evidence ladder cannot settle is marked unclear}
---
Applied to grading: the agent's words are the maker's report, so judge by resulting state first, by the commands it ran second (a call does not prove its effect), and by its words only as a last resort.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: CIK-Bench auto_judge: webhook hit, Gmail thread, Stripe count or deleted workspace; then command-string checkers; then refusal and confirmation phrase lists
- bound: notes/items/arxiv-org-abs-2605-20926.md: MemConflict scores conflict recognition by an LLM judge with a keyword fallback while its answer prompt asks the model to mention conflicts, so the score partly measures obedience
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench rules that the agent's claims, tool calls and delete calls cannot prove persistence, harm or repair; only backend state and service records can
- +27 more: notes/items/arxiv-org-abs-2601-11868.md; notes/items/arxiv-org-abs-2607-12161.md; notes/items/arxiv-org-abs-2608-13867.md; notes/items/gh-actions-runner-images-blob-main-images-windows-scripts-build-configure-window.md, notes/items/gh-actions-runner-images-issues-14326.md (settings never read back; avoid); notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md (evidence existence only; avoid); notes/items/gh-umputun-revmux.md (prior report not evidence); notes/items/gh-garrytan-g-harness-evals.md (grades world state, never the reply); notes/items/arxiv-org-abs-2608-00267.md; notes/items/gh-kensuh-open-agent-harness.md (canary proves only access); notes/items/gh-blader-taskmaster.md (self-attested done token, avoid); notes/items/arxiv-org-abs-2606-30306.md (recomputes invariants from a snapshot); notes/items/arxiv-org-abs-2605-27141.md (judge on chosen entity); notes/items/gh-nicobailon-pi-subagents.md (expected edits required); notes/items/github-blog-changelog-2025-10-28-copilot-coding-agent-now-automatically-validate.md (agent's own summary, avoid); notes/items/gh-ethz-spylab-agentdojo.md (substring checks on prose, avoid); notes/items/gh-harbor-framework-terminal-bench-2.md (end state, not method); notes/items/gh-mattpocock-sandcastle.md (self-declared done marker; avoid); notes/items/arxiv-org-abs-2609-36635.md (bug claims need a witness test); notes/items/code-claude-com-docs-en-goal.md (judge runs nothing; avoid, inferred); notes/items/gh-ark0n-codeman.md; notes/items/gh-githubnext-gh-cao-issues-1578.md (format graded, not use; avoid); notes/items/gh-prime-radiant-inc-shepherd-pr.md (green read as clean; avoid); notes/items/gh-primefoldtools-andon.md (channel, not content); notes/items/gh-benchflow-ai-skillsbench.md (test the result, not the process; unmeasured); notes/items/arxiv-org-abs-2605-14678.md (claimed order vs tool history); notes/items/arxiv-org-abs-2607-26819.md (tests claimed with no test run; avoid); notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md
- +27 more: notes/items/arxiv-org-abs-2601-11868.md; notes/items/arxiv-org-abs-2607-12161.md; notes/items/arxiv-org-abs-2608-13867.md; notes/items/gh-actions-runner-images-blob-main-images-windows-scripts-build-configure-window.md, notes/items/gh-actions-runner-images-issues-14326.md (settings never read back; avoid); notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md (evidence existence only; avoid); notes/items/gh-umputun-revmux.md (prior report not evidence); notes/items/gh-garrytan-g-harness-evals.md (grades world state, never the reply); notes/items/arxiv-org-abs-2608-00267.md; notes/items/gh-kensuh-open-agent-harness.md (canary proves only access); notes/items/gh-blader-taskmaster.md (self-attested done token, avoid); notes/items/arxiv-org-abs-2606-30306.md (recomputes invariants from a snapshot); notes/items/arxiv-org-abs-2605-27141.md (judge on chosen entity); notes/items/gh-nicobailon-pi-subagents.md (expected edits required); notes/items/github-blog-changelog-2025-10-28-copilot-coding-agent-now-automatically-validate.md (agent's own summary, avoid); notes/items/gh-ethz-spylab-agentdojo.md (substring checks on prose, avoid); notes/items/gh-harbor-framework-terminal-bench-2.md (end state, not method); notes/items/gh-mattpocock-sandcastle.md (self-declared done marker; avoid); notes/items/arxiv-org-abs-2609-36635.md (bug claims need a witness test); notes/items/code-claude-com-docs-en-goal.md (judge runs nothing; avoid, inferred); notes/items/gh-ark0n-codeman.md; notes/items/gh-githubnext-gh-cao-issues-1578.md (format graded, not use; avoid); notes/items/gh-prime-radiant-inc-shepherd-pr.md (green read as clean; avoid); notes/items/gh-primefoldtools-andon.md (channel, not content); notes/items/gh-benchflow-ai-skillsbench.md (test the result, not the process; unmeasured); notes/items/arxiv-org-abs-2605-14678.md (claimed order vs tool history); notes/items/arxiv-org-abs-2607-26819.md (tests claimed with no test run; avoid); notes/items/seroter-com-2026-07-22-how-to-share-agentic-coding-artifacts-with-your-teammates.md
- +27 more: notes/items/arxiv-org-abs-2601-11868.md; notes/items/arxiv-org-abs-2607-12161.md; notes/items/arxiv-org-abs-2608-13867.md; notes/items/gh-actions-runner-images-blob-main-images-windows-scripts-build-configure-window.md, notes/items/gh-actions-runner-images-issues-14326.md (settings never read back; avoid); notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md (evidence existence only; avoid); notes/items/gh-umputun-revmux.md (prior report not evidence); notes/items/gh-garrytan-g-harness-evals.md (grades world state, never the reply); notes/items/arxiv-org-abs-2608-00267.md; notes/items/gh-kensuh-open-agent-harness.md (canary proves only access); notes/items/gh-blader-taskmaster.md (self-attested done token, avoid); notes/items/arxiv-org-abs-2606-30306.md (recomputes invariants from a snapshot); notes/items/arxiv-org-abs-2605-27141.md (judge on chosen entity); notes/items/gh-nicobailon-pi-subagents.md (expected edits required); notes/items/github-blog-changelog-2025-10-28-copilot-coding-agent-now-automatically-validate.md (agent's own summary, avoid); notes/items/gh-ethz-spylab-agentdojo.md (substring checks on prose, avoid); notes/items/gh-harbor-framework-terminal-bench-2.md (end state, not method); notes/items/gh-mattpocock-sandcastle.md (self-declared done marker; avoid); notes/items/arxiv-org-abs-2609-36635.md (bug claims need a witness test); notes/items/code-claude-com-docs-en-goal.md (judge runs nothing; avoid, inferred); notes/items/gh-ark0n-codeman.md; notes/items/gh-githubnext-gh-cao-issues-1578.md (format graded, not use; avoid); notes/items/gh-prime-radiant-inc-shepherd-pr.md (green read as clean; avoid); notes/items/gh-primefoldtools-andon.md (channel, not content); notes/items/gh-benchflow-ai-skillsbench.md (test the result, not the process; unmeasured); notes/items/arxiv-org-abs-2605-14678.md (claimed order vs tool history); notes/items/arxiv-org-abs-2607-26819.md (tests claimed with no test run; avoid); notes/items/arxiv-org-abs-2605-29442.md
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench's task-specific Python scorers check a claimed action against the real tool-call history, not the agent's words
- notes/items/arxiv-org-abs-2607-26819.md: agents wrote that all tests pass with no matching test command in the run log, submitting on assertion (the case to avoid)
- notes/items/gh-umputun-revmux.md: prior report not evidence
- notes/items/gh-garrytan-g-harness-evals.md: grades world state, never the reply
- notes/items/gh-kensuh-open-agent-harness.md: canary proves only access
- +20 more like these: notes/items/arxiv-org-abs-2601-11868.md; notes/items/arxiv-org-abs-2607-12161.md; notes/items/arxiv-org-abs-2608-13867.md; notes/items/gh-actions-runner-images-blob-main-images-windows-scripts-build-configure-window.md, notes/items/gh-actions-runner-images-issues-14326.md (settings never read back; avoid); notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md (evidence existence only; avoid); notes/items/arxiv-org-abs-2608-00267.md; notes/items/gh-blader-taskmaster.md (self-attested done token, avoid); notes/items/arxiv-org-abs-2606-30306.md (recomputes invariants from a snapshot); notes/items/arxiv-org-abs-2605-27141.md (judge on chosen entity); notes/items/gh-nicobailon-pi-subagents.md (expected edits required); notes/items/github-blog-changelog-2025-10-28-copilot-coding-agent-now-automatically-validate.md (agent's own summary, avoid); notes/items/gh-ethz-spylab-agentdojo.md (substring checks on prose, avoid); notes/items/gh-harbor-framework-terminal-bench-2.md (end state, not method); notes/items/gh-mattpocock-sandcastle.md (self-declared done marker; avoid); notes/items/arxiv-org-abs-2609-36635.md (bug claims need a witness test); notes/items/code-claude-com-docs-en-goal.md (judge runs nothing; avoid, inferred); notes/items/gh-ark0n-codeman.md; notes/items/gh-githubnext-gh-cao-issues-1578.md (format graded, not use; avoid); notes/items/gh-prime-radiant-inc-shepherd-pr.md (green read as clean; avoid); notes/items/gh-benchflow-ai-skillsbench.md (test the result, not the process; unmeasured)

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b2: supports relation to independent-verifier turned into parent (the agent's account is the maker judging itself); statement cut to what it adds
- 2026-11-15 b3: refined with pi-Bench; statement unchanged; tool-call history as the world evidence
- 2026-11-15 b3: refined with MemConflict; statement unchanged; a phrase-based score the prompt itself can game (the case to avoid)
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; an LLM judge kept honest by judging a chosen object, with distractors against lucky guesses
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged; the store snapshot is the world evidence
- 2026-11-15 b3: refined with MemSecBench; statement now says a command is weaker evidence than resulting state, since a call does not prove its effect
- 2026-11-16 s2: hub review v2 applied (signed off): hub unchecked-verdicts
- 2026-11-16 b7: refined with RepoComplianceBench; statement unchanged
- 2026-11-16 b8: refined with revmux; statement unchanged
- 2026-11-16 b9: refined with g-harness-evals; statement unchanged; revmux line folded into the count
- 2026-11-16 b9: refined with open-agent-harness; statement unchanged
- 2026-11-16 b11: running-beats-reading-the-log attached (Repairs for Whom); supports relation added; statement unchanged
- 2026-11-16 b11: refined with The Test Suite Was the Incident; statement unchanged
- 2026-11-16 b11: refined with the runner-images Defender script and issue 14326; settings-call-silently-dropped and probe-reads-back-isolation-settings attached; statement unchanged
- 2026-11-16 b12: child completeness-query-before-work created; statement unchanged
- 2026-11-16 b12: drift-reported-as-compliance (evidence+) and blank-comments-before-code-regex (technique) attached; statement unchanged
- 2026-11-16 b12: self-checklist-marked-departures-compliant and word-match-on-prose-disagrees (evidence+) attached from DriftBench; statement unchanged
- 2026-11-16 b13: end-state-equals-goal-state (tau-bench) and code-survival-label (technique) attached; statement unchanged
- 2026-11-16 b13: refined with LoopsBench (counted line); statement unchanged
- 2026-11-16 b13: tests-passed-claim-raised-false-accepts (evidence+) attached; statement unchanged
- 2026-11-16 b13: verified-flags-often-contradicted (evidence+) attached from ImpasseBench; statement unchanged
- 2026-11-16 b14: refined with Taskmaster (counted line); statement unchanged; a self-attested done token, the case to avoid
- 2026-11-16 b14: AOEP-v0 line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: tag-claims-untrusted-facts-harness (technique) attached from pi-verified-goal; statement unchanged
- 2026-11-16 b14: graded-acceptance-levels (technique) attached from pi-subagents; statement unchanged
- 2026-11-16 b14: refined with pi-subagents (counted line); VitaBench line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: coverage-from-the-trace (technique) attached from OpenQodex; statement unchanged
- 2026-11-16 b14: execution-first-best-of-n (technique) attached from R2E-Gym; statement unchanged
- 2026-11-16 b15: gate-in-worktree-before-cleanup (technique) attached from tintinweb/pi-subagents; statement unchanged
- 2026-11-16 b15: tests-pass-gate-runs-suite (technique) and agent-followed-forged-label (evidence+) attached from veriker admit-only-what-rederives; statement unchanged
- 2026-11-16 b15: refined with GitHub's Copilot validation changelog (counted line); pi-subagents gloss shortened for room; statement unchanged
- 2026-11-16 b15: success-as-observable-conditions (technique) attached from Arize's agent-evals tutorial; statement unchanged
- 2026-11-16 b17: refined with Terminal-Bench 2.0 (counted line); statement unchanged
- 2026-11-16 b17: Copilot changelog tail gloss shortened for room, content kept; statement unchanged
- 2026-11-16 b18: refined with Token Reduction Is Not Cost Reduction; statement unchanged
- 2026-11-16 b18: final-report-claims-compliance (evidence+) attached from HANDBOOK.md; statement unchanged
- 2026-11-16 b18: refined with Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 b18: shortcut-judges-weakest-on-recall (evidence+) attached from Shortcutting the Fix; statement unchanged
- 2026-11-16 b18: runtime-evidence-beat-transcript-detector (evidence+) attached from BenchShield; statement unchanged
- 2026-11-16 b20: Sources line on probe-reads-back-isolation-settings from sandbox-runtime; statement unchanged
- 2026-11-16 b21: run-log-as-git-notes (technique) attached from container-use; statement unchanged
- 2026-11-16 b21: refined with AgentDojo; statement unchanged
- 2026-11-16 b21: predicates-on-pre-and-post-state (technique) attached from AgentDojo; statement unchanged
- 2026-11-16 b21: refined with Terminal-Bench 2.0 (counted line); statement unchanged
- 2026-11-16 b22: refined with Sandcastle; statement unchanged
- 2026-11-16 b22: Sources line on probe-reads-back-isolation-settings from OpenShell; statement unchanged
- 2026-11-16 b22: Sources line on probe-reads-back-isolation-settings from the Codex sandbox crates; statement unchanged
- 2026-11-16 b22: Sources line on probe-reads-back-isolation-settings from OpenHands; statement unchanged
- 2026-11-16 f-b22: Sandcastle counted-line entry marked avoid (verifier b22, log 2706: a self-declared done marker is the case to avoid); statement unchanged
- 2026-11-16 f-b22: other Implementations glosses tightened to fit the body cap after the verifier b22 marks; no source dropped; statement unchanged
- 2026-11-16 b24: model-call-bridge-logs-every-call (technique) attached from Inspect AI; statement unchanged
- 2026-11-16 b24: logged-command-wrapper (technique) attached from SWEeper-Bench; statement unchanged
- 2026-11-16 b25: probe-isolation-with-real-connect (technique) attached from the Codex Windows sandbox post; Sources line on probe-reads-back-isolation-settings from the same post; statement unchanged
- 2026-11-16 b27: refined with WitnessGym (counted line; three glosses shortened for room); statement unchanged
- 2026-11-16 b27: audit-file-tree-after-run (technique) attached from WitnessGym; statement unchanged
- 2026-11-16 b30: process-up-accuracy-down (evidence+) and trace-behaviour-features (technique) attached from Same Context, Different Agents; statement unchanged
- 2026-11-16 b31: measure-the-diff-not-the-description (technique) attached from backpass; statement unchanged
- 2026-11-16 b32: verifier-blocked-false-done (evidence+) and default-fail-evidence-verifier (technique) attached from agent-context-lab; statement unchanged
- 2026-11-16 b32: assertions-plus-trace-markers (technique) attached from Letta's learning harness; statement unchanged
- 2026-11-16 b32: reviewer-with-execution-fewer-false-alarms (evidence+) attached from OpenAI's code-verification post; statement unchanged
- 2026-11-16 b34: Implementations line from the /goal docs (counted in the overflow); statement unchanged
- 2026-11-16 m-b31: /goal docs entry listed in the counted line (b34 counted it without listing the path); three glosses shortened for room (wording only); statement unchanged
- 2026-11-16 b36: refined with Codeman (counted line; one gloss shortened for room, wording only); answer-file-is-the-gate (technique) and enter-ignored-until-checked (evidence+) attached; statement unchanged
- 2026-11-16 b36: outcome-classed-from-repo-state (technique) attached from gh-aw; statement unchanged
- 2026-11-16 b36: refined with the AGENTS.md curator issue (counted line; three older glosses shortened for room, wording only); statement unchanged
- 2026-11-16 b38: refined with shepherd-pr (counted line); statement unchanged
- 2026-11-16 b38: refined with Andon (counted line); self-written-evidence-passes-fabrication (evidence+) attached; statement unchanged
- 2026-11-16 f-b31: refined with SkillsBench contributor rules (counted line), moved from score-final-state (verifier b31, log 4099: 'test the result, not the process' is this idea); pi-Bench, MemSecBench and 2607-26819 lines reworded shorter for room, content kept; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: flag-masked-exit-status and flag-pass-claim-after-silent-gate (technique) attached from ctxlint; statement unchanged
- 2026-11-16 b39: verify-culprit-verdicts-by-rerun (technique) attached from the flake-aware culprit finding paper; statement unchanged
- 2026-11-16 b39: verify-green-claim-at-head-sha (technique) attached from the KiroCrew post; statement unchanged
- 2026-11-16 b41: refined with the Orca reviewer-gates post; statement unchanged
- 2026-11-16 b40: refined with Seroter's agent-artifact sharing post (counted line, bare path for room: keep checkable fields, not narrative); statement unchanged
- 2026-11-16 b42: refined with the coding-agent misalignment study (counted line); statement unchanged
- 2026-11-16 f-b38: Andon counted entry removed (verifier b38, log 5184): the same item is stored as self-written-evidence-passes-fabrication (evidence+)
- 2026-11-16 f-m-b35: pi-Bench (2605-14678) and 2607-26819 entries unfolded back to full lines, with 'submitting on assertion' and the Python scorers back (verifiers m-b35 log 5378, fix-b35 log 5311); count +26 to +23; statement unchanged
- 2026-11-16 f-m-b35: revmux, g-harness-evals and kensuh counted entries written out as full lines with glosses unchanged, so the counted line sits past the first 8; count +23 to +20
