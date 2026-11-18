---
name: Reflection raised a QA agent from 34 to 53 correct over trials
kind: finding
attached_to:
  - {to: verbal-reflection-on-failure, as: evidence+}
---
On 100 sampled multi-hop questions, a tool-using agent without reflection got 34 right in each of 5 trials; with written self-reflections between trials it went from 32 in trial 1 to 51 after 5 and 53 after 7.

## Sources
- sources/repos/noahshinn__reflexion.md: hotpotqa_runs logs; one sample of 100, one run per configuration, model not recorded in logs; retries only on answers judged wrong against the key, an oracle signal

## History
- 2026-11-18 b144: created from the Reflexion repo run logs
