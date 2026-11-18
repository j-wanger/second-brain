---
name: "Run without the new component before blaming it for failures"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Rerun the same tasks without it first. Every setup has a background failure rate, and without that baseline it is blamed on the component.

## Sources
- sources/repos/google__gvisor.md: Tencent's failure triage runs each test under runc and runsc in parallel, filters failures not specific to gVisor, then has a model write root-cause reports that humans review (unmeasured)
- sources/repos/voidzero-dev__vite-plus.md: the reproduction agent also runs a control case with the trigger removed or changed, to rule out an unrelated failure, then stops after one clear reproduction (unmeasured)

## History
- 2026-11-18 c: demoted from idea baseline-before-blaming-a-component: Opens 'Applied to failures after adding a component': 'rerun the same tasks without it first' is the 'baseline' rung of ablation-ladder applied to failure rates.
