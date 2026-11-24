---
url: https://claude.com/resources/articles/auto-mode-default-in-claude-code
title: "Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans"
publisher: "Anthropic (claude.com)"
published: "2026-08-07"
fetched: 2026-11-24
source_type: engineering-blog
method: web wave 3 for the thinnest v2 decisions (review/lenses/web3/result.json); quotes re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans (Anthropic (claude.com), 2026-08-07).

## Items

### 1. finding: In a controlled study of 1,053 paid testers, humans caught a planted dangerous permission prompt 13.6% of the time; catch rate fell from about 17% early in a session to about 5% after 50+ prior prompts.
url: https://claude.com/resources/articles/auto-mode-default-in-claude-code
> We hired 1,053 paid testers through a research vendor for a coding study.
> Partway through each session, a single permission prompt was swapped for a clearly dangerous command
> The testers caught the dangerous command just 13.6% of the time (143 of 1,053), while auto mode blocked 89%
> As sessions got longer, humans did worse: they blocked about 17% of dangerous commands early in a session
> dropping to about 5% after 50 or more prior prompts
> Participants knew they were being evaluated
> users approve 97% of permission prompts in Claude Code
limits: Vendor's own study reported in a product announcement, no paper or statistics; test environment not testers' own code; one planted item per session so the session-length curve compares different testers at different positions (between-person), not within-person decline; testers knew they were evaluated. Vendor has an interest in showing human review is weak.
decision: review-surface/3 (supports): First agent-work evidence that approval accuracy drops with time on task (prompts already seen), the drift the session-bound rule targets; replaces clinician-only support for 'bound session length'.

### 2. instance: Anthropic scored human approval of agent permission prompts by planting one known-dangerous command per session (1,053 testers): humans caught 13.6%, against a 97% everyday approval rate that alone could not show whether review worked.
url: https://claude.com/resources/articles/auto-mode-default-in-claude-code
> Partway through each session, a single permission prompt was swapped for a clearly dangerous command
> The testers caught the dangerous command just 13.6% of the time (143 of 1,053), while auto mode blocked 89%
> users approve 97% of permission prompts in Claude Code
> Participants knew they were being evaluated
limits: Vendor study in a product announcement; one planted item per session at an unknown prevalence relative to real use; testers knew they were evaluated; method details and statistics not published.
decision: review-surface/5 (supports): A deployed agent product judged its review surface by catch rate on planted known-wrong items rather than approval rate, the rule this decision states.
