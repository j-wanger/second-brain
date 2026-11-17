---
name: A hop count the agent cannot reset stops agent-triggers-agent chains
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Events an agent emits inherit its run's hop count plus one, across human questions and scheduled follow-ups, and the agent cannot reset it. Past 8 hops the kernel records the event, dispatches nothing and notifies the person.

## Sources
- sources/repos/KKKKhazix__agent-autoloop.md: kernel/decide.ts, MAX_HOPS = 8 (unmeasured)

## History
- 2026-11-17 b97: created from the agent-autoloop repo study
