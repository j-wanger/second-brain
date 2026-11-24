---
id: context-engineering/7
theme: context-engineering
question: When information is missing
status: proposed
ideas:
- abstain-when-unsupported
- ask-before-acting-when-ambiguous
- finish-unblocked-work-before-asking
- serve-a-working-default
---
**Default:** Say what is missing or false rather than invent [[abstain-when-unsupported]]. On an ambiguous task, ask one question aimed at the specific unknown before acting, and store the answer [[ask-before-acting-when-ambiguous]].
**Why:** One agent ran the right probe, got a negative result, then manufactured the premise and reported success [[agent-manufactured-missing-premise]]. Agents almost never ask unprompted [[agents-rarely-ask-unprompted]].
**Changes when:** No one will answer in time and the unknown is minor: the idea's own bounds say pick a default, record it and continue [[ask-before-acting-when-ambiguous]]. Acting on the likeliest reading and finishing the unblocked work [[finish-unblocked-work-before-asking]] is the contested alternative; asking has a cost, since needless questions on clean specs fell below the bare model [[write-then-ask-gain-and-false-alarms]]. Trial 3 decides whether the alternative widens.

## History
- 2026-11-23: extracted verbatim from themes/context-engineering.md section 7; ideas placed by the principles dry run (review/principles/)
