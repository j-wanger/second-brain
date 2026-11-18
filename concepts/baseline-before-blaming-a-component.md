---
name: Run without the new component before blaming it for failures
aliases: [native baseline for compatibility, background failure rate]
kind: process
parent: ablation-ladder
io: {input: "failures seen after adding a component, such as a sandbox or runtime", operation: "rerun the same tasks without the component and keep only failures that occur with it alone", output: "failures attributable to the component"}
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: replay-diff-regression-noise-or-drift, type: overlaps, why: "shared: separate a real difference from background noise before counting it; differs: that one replays recorded runs, this one reruns tasks without a new component"}
status: dropped
demoted_to: baseline-before-blaming-a-component
---
Applied to failures after adding a component, such as a sandbox or runtime: rerun the same tasks without it first. Every setup has a background failure rate, and without that baseline it is blamed on the component.

## Implementations
- sources/repos/google__gvisor.md: Tencent's failure triage runs each test under runc and runsc in parallel, filters failures not specific to gVisor, then has a model write root-cause reports that humans review (unmeasured)
- sources/repos/voidzero-dev__vite-plus.md: the reproduction agent also runs a control case with the trigger removed or changed, to rule out an unrelated failure, then stops after one clear reproduction (unmeasured)

## History
- 2026-11-17 b129: created from the gVisor repo study; ablation-ladder attributes gains, while this attributes failures against a baseline's background rate
- 2026-11-18 b162: refined with the Vite+ repo study; statement unchanged
- 2026-11-18 c: demoted to technique baseline-before-blaming-a-component on ablation-ladder: Opens 'Applied to failures after adding a component': 'rerun the same tasks without it first' is the 'baseline' rung of ablation-ladder applied to failure rates.
