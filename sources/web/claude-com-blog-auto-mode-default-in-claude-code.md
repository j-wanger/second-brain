---
url: https://claude.com/blog/auto-mode-default-in-claude-code
title: "Auto mode is now the default in Claude Code for Pro, Max, and Team plans"
publisher: "Anthropic (claude.com blog)"
published: "2026-08-07 (updated 2026-10-22)"
fetched: 2026-11-24
source_type: eval-report
method: web wave 3 for the thinnest v2 decisions (review/lenses/web3/result.json); quotes re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Auto mode is now the default in Claude Code for Pro, Max, and Team plans (Anthropic (claude.com blog), 2026-08-07 (updated 2026-10-22)).

## Items

### 1. finding: In a controlled study of 1,053 testers shown one dangerous command mid-session, humans blocked it 13.6% of the time (about 17% early, about 5% after 50+ prompts); field users approve 97% of permission prompts but reject 39% of plans.
url: https://claude.com/blog/auto-mode-default-in-claude-code
> The testers caught the dangerous command just 13.6% of the time (143 of 1,053),
> while auto mode blocked 89% of the same commands (937 of 1,053).
> they blocked about 17% of dangerous commands early in a session,
> dropping to about 5% after 50 or more prior prompts,
> users approve 97% of permission prompts in Claude Code.
> for example, when Claude presents a plan for approval, users reject 39% of them.
> But for individual permissions requests, the rejection rate is only 3%.
limits: Vendor study promoting its own classifier. Testers worked in a purpose-built environment, not their own code; approving never ran the command; one dangerous prompt per session. Measures per-command approval prompts in general, not a short written list of named irreversible actions, and does not test consent that names the step.
decision: agent-boundaries/4 (condition): Fires the 'Changes when' clause: measured approval data show people confirm dangerous gated steps unread, with decay over prompts; plan-level approval draws far more rejections than per-action prompts.
