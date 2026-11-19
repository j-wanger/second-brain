---
name: Check a setting by its effect, not its form
aliases: [setting with no effect, option never wired, inert switch, ranking weights silently ignored, printed score versus order, Check a ranking weight by the order it produces]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: learn-provider-limits-from-responses, type: overlaps, why: "shared: a declared value is checked against observed behaviour; differs: there any setting is checked by the behaviour it changes, here a provider's limit is learned continually from accepted and refused requests"}
  - {to: check-agent-config-in-code, type: overlaps, why: "shared: an agent's setup can be silently unwired; differs: that one catches malformed configuration by form, this one a well-formed setting with no effect"}
cap_exempt: "2026-11-18 set on main: consolidation merge, lines kept verbatim"
---
A well-formed setting can have no effect, for example an off switch wired as one term of an OR. Check a setting by the behaviour it changes, such as request counts with and without it.

## Implementations


- sources/repos/JinyiHan99__Skill-Use-Bench.md: rubric rules record a consensus level, some low, but the scorer reads only the judge question (the case to avoid)
- sources/repos/MSR-Orchard__Self-HPO.md: the proposed harness audits with git diff --cached HEAD, which the proposer prompt warns misses unstaged changes (the case to avoid, unmeasured)
- notes/items/gh-tobi-qmd.md: a full-text index sorted by its default rank ignored column weights; qmd sorts by the weighted expression explicitly (toy table, unmeasured on a live index)
- notes/items/gist-github-com-flamerix-ai-c3905705cc4205e5de3011fa2e74efce.md: the authors compare forks per run with no hook, the hook loaded but passive, and the hook active (5 / 5 / 0), and count requests by source
- sources/repos/EveryInc__compound-engineering-plugin.md: a host's label or requested foreground mode does not fix how a subagent returns; collect it by the observed shape (terminal outcome, launch receipt, or none, which fails closed) (unmeasured)
- sources/repos/GitGuardian__ggshield.md: whether a post-tool block withholds output from the model depends on the agent; one agent swaps in the block reason, so the hook stopped reporting that case as exposed (unmeasured)
- notes/items/learn-chatgpt-com-docs-hooks.md: Codex skips a well-formed hook whose hashed declaration changed until someone re-trusts it, and a bypass flag removes the check, so unattended runs need an install check that proves the hook ran (unmeasured)
- sources/repos/K9i-0__ccpocket.md: a guide skill forbids answering about the agent's own permission rules from memory: check the docs, then test at least one allowed and one blocked command, and report doc and locally verified facts apart (unmeasured)
## History
- 2026-11-17 f-b78: created (verifier b78, log 11913): b78's store_gap said no idea says to verify a setting by its observed effect, which makes the outcome new; disable-option-never-disabled moved here from check-agent-config-in-code
- 2026-11-17 f-b85: refined with the Codex hooks study, line moved from check-agent-config-in-code (verifier b85, log 12890); statement unchanged
- 2026-11-17 b93: refined, Implementations line from the compound-engineering plugin repo study
- 2026-11-17 b94: refined with the ggshield AI-hook repo note; statement unchanged
- 2026-11-17 b96: refined with the Skill-Use-Bench repo (case to avoid); statement unchanged
- 2026-11-17 b97: approval-on-request-acted-as-never and requested-effort-resolved-differently (evidence+) attached and refined with ccpocket; statement unchanged
- 2026-11-17 b97: fail-run-on-effort-downgrade (technique) attached from open-agent-harness; statement unchanged
- 2026-11-17 b98: refined with the Self-HPO repo study; statement unchanged
- 2026-11-17 f-m-b95: trim repaired (verifier m-b95, log 14331): the ccpocket line again says 'the agent's own permission rules' and that doc facts and locally verified facts are reported apart; the Self-HPO line again rests on the proposer prompt's warning; room found by cutting phrasing (Skill-Use-Bench's 'so consensus has no effect', Self-HPO's 'so the audit can silently see no change'), not claims; statement unchanged
- 2026-11-18 b147: sandbox-flags-weaker-than-named attached from the OpenQodex repo study; statement unchanged
- 2026-11-18 b149: pr-skill-no-gain-over-compliant-control (evidence+) attached from the shepherd-pr repo study; statement unchanged
- 2026-11-18 b155: flag-abandoned-tool-surface and refuse-unenforceable-arm-knobs (technique), timeout-flag-never-reached-kill-switch (evidence+) attached from the codeprobe repo study; statement unchanged
- 2026-11-18 b155: configured-treatment-never-executed (evidence+) attached from the engineering-reliable-coding-agents repo study; statement unchanged
- 2026-11-18 b156: docstring-edit-broke-tool-registration (evidence+) attached from the cap-evolve repo study; statement unchanged
- 2026-11-18 f-b151: overlaps relation to the new idea learn-provider-limits-from-responses (verifier b151, log 20214); statement unchanged
- 2026-11-18 c: merged in check-ranking-by-order ('Check a weighting by the order of results it produces, not by the scores' is the same rule as 'Check a setting by the behaviour it changes', with ranking weights as the narrower example; check-a-setting-by-its-effect already lists it via weights-change-only-printed-score.)
- 2026-11-18 c: recheck-instructions-on-every-release demoted to technique recheck-instructions-on-every-release, attached here ('Re-run behavioural checks of them on each such change' is a way to 'check a setting by the behaviour it changes', applied to rule files, skills and hooks; its own statement opens 'Applied to agent instructions'.)
- 2026-11-18 c: injection-cap-depends-on-channel demoted to finding injection-cap-depends-on-channel, attached here (Its support is one host's documented caps ('one host can cut injected context in one channel and pass it whole in another'), and its rule 'check how much arrives' is the case of 'check a setting by the behaviour it changes'.)
- 2026-11-18 c: guard-survives-runtime-change demoted to technique guard-survives-runtime-change, attached here (Fails (4): a guard that 'can fail open silently under another' runtime is a well-formed setting with no effect; 'check a setting by the behaviour it changes' already decides that the guard is tested per runtime.)
- 2026-11-18 c: run-each-runtime-through-one-scripted-session demoted to technique run-each-runtime-through-one-scripted-session, attached here (Fails (4): running 'the same scripted session that exercises every primitive' and comparing 'step by step' is a specific way to 'check a setting by the behaviour it changes' across runtimes.)
- 2026-11-18 f-assess: grader-fixes-kept-the-ranking (evidence-) attached (assessment item 6): correcting an ignored scorer field barely moved the ranking; statement unchanged
- 2026-11-18 f-assess: sandbox-flags-weaker-than-named (evidence-) attached (assessment item 6): the event stream an effect check reads missed shell commands in one run; statement unchanged
