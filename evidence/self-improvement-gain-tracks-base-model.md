---
name: "A self-improvement loop's gain depends on the base model"
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
The same self-improvement loop can gain more on a larger base model and little on a weaker model family, so a gain shown on one base model says little about another.

## Sources
- sources/repos/LeapLabTHU__Absolute-Zero-Reasoner.md: source of the self-play-gain-grew-with-model-size finding (evidence+); no separate instance

## History
- 2026-11-18 c: demoted from idea self-improvement-gain-tracks-base-model: 'the same self-improvement loop can gain more on a larger base model' is one measured self-play result (Absolute-Zero) that supports 'a change's value ... belongs to the agent that will run it: model, prompt ...'; its only Implementations line points to that finding.
