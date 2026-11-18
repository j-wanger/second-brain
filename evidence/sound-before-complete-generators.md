---
name: "Ask for sound input generators before complete ones"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: checker-sees-intent-not-code, as: technique}
---
Ask for input strategies that are sound, producing only inputs the code expects, before complete; 90% complete is enough.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: hypo.md step 4
- notes/items/gh-mmaaz-git-agentic-pbt.md: hypo.md input-domain rule; callers are read to learn implicit preconditions
- notes/items/arxiv-org-abs-2610-34487.md: Agentic-PBT prompt hypo.md, part 3; not ablated
- notes/items/red-anthropic-com-2026-property-based-testing.md: the hypo command strategy guidance, also: add no size caps the code does not need; unmeasured

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
- 2026-11-16 b55: Sources line added, from the agentic-pbt repo note
- 2026-11-16 m-b55: merged in sound-over-complete-generators (b56, the same hypo.md rule to prefer sound input generators to complete ones); its Sources line moved here and its attachment to measure-checker-on-a-panel
- 2026-11-16 m-b55: merged in sound-inputs-before-complete (b58, the same hypo.md strategy guidance, from the Anthropic red team post); its Sources line moved here
- 2026-11-16 f-b55: attached as technique to checker-states-input-domain (verifier b55, log 8438): generators that produce only valid inputs is stating which inputs are valid
- 2026-11-16 f-m-b55: 'add no size caps the code does not need' restored to the red team Sources line (verifier m-b55, log 9031): the merge had dropped it
