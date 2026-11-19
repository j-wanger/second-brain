---
name: Give a model a better contract, not a request to think harder
aliases: [contract over reasoning effort, output contract and verification loop]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: match-instruction-form-to-failure, type: overlaps, why: "shared: fix a shortfall by the form of the instruction; differs: this one names what to give (output contract, verification step, grounding rules) in place of more reasoning"}
---
When a model's answers fall short, give it a better contract (an explicit output contract, a verification step, grounding rules) rather than asking it to reason harder, and run unrelated jobs as separate runs.

## Implementations
- sources/repos/KenSuh__open-agent-harness.md: a vendored prompting guide lists asking for more reasoning instead of a better contract as an antipattern, adds a verification-loop block, and splits review, fix and docs work into separate runs (unmeasured)
- sources/repos/openai__codex-plugin-cc.md: a bundled prompting skill says to tell the delegate what done looks like, add grounding and verification rules, keep one task per run, and tighten the prompt before raising reasoning (unmeasured)
- sources/repos/uw-syfi__TraceLab.md: a data-QA agent's prompt makes the database the source of truth and requires a run_python call before any numeric answer; examples are templates, not facts (unmeasured)

## History
- 2026-11-17 f-b97: created (verifier b97, missed item 24): the open-agent-harness note states this idea and b97 logged no outcome for it; no idea covered it; placed under wasted-model-calls, the closest hub
- 2026-11-18 b146: refined with the codex-plugin-cc repo study; statement unchanged
- 2026-11-18 b162: refined with the TraceLab repo study; statement unchanged
