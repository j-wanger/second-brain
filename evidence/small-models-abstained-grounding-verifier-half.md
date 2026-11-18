---
name: Small models abstained rather than invent figures; a grounding verifier caught about half of provoked ones
kind: finding
attached_to:
  - {to: abstain-when-unsupported, as: evidence+}
  - {to: deterministic-baseline-first, as: evidence+}
---
Across 91 episodes of deliberate elicitation, two small models produced zero numeric fabrications, abstaining or mis-adding instead. On a provoked corpus with 11 fabrications, a deterministic grounding verifier caught 0.55, with 0 false positives on 55 healthy runs.

## Sources
- sources/repos/sunnydubey1111__agent-trajectory-sentinel.md: repo README and derail/monitor/grounding_verify.py; qwen2.5:7b and :3b, monetary claims only; the statistical monitor missed numeric hallucination

## History
- 2026-11-18 b158: created from the agent-trajectory-sentinel repo study
