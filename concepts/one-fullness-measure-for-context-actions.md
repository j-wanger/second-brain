---
name: Everything that reacts to context fullness reads one measure
aliases: [shared fullness measure, truncation and compaction disagree]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: persist-state-before-context-loss, type: supports, why: "a compaction that never fires because its own measure under-counts gives the agent no point at which to save state"}
---
Every mechanism that reacts to context fullness, such as tool-output truncation and compaction, reads one shared measure. Measured separately they disagree: tool output gets cut while compaction never fires, and the agent stalls.

## Implementations
- sources/repos/eous__turnstone-memory.md: the project memory records as a durable rule that truncation and compaction must read one fullness measure (unmeasured)
- sources/repos/omnara-ai__omnara.md: one usable-input budget (window minus output reserve minus a margin of 1/20 of the window, floored and capped) sizes the kept recent tail and triggers compaction (unmeasured)
- sources/repos/omnara-ai__omnara.md: compaction starts when the pre-flight estimate passes that budget or the provider returns a context-window or payload-too-large error, and the turn ends with an error once no safe reduction remains (unmeasured)

## History
- 2026-11-17 b123: created from the turnstone-memory repo study; no idea covered two context mechanisms reading different fullness measures
- 2026-11-17 f-b123: turnstone-memory line keeps only the durable rule; the observed dead zone moved to the finding split-fullness-measures-dead-zone (verifier b123, log 17167); statement unchanged
- 2026-11-18 b145: refined with the Omnara repo study; statement unchanged
- 2026-11-18 b145: second line from the Omnara repo study; statement unchanged
- 2026-11-18 f-b139: turn-total-overstated-context-fill (evidence+) attached, split from context-fill-from-last-call's Sources line (verifier b139, log 19114); statement unchanged
