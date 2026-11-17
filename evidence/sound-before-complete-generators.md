---
name: "Ask for sound input generators before complete ones"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
  - {to: measure-checker-on-a-panel, as: technique}
---
Ask for input strategies that are sound, producing only inputs the code expects, before complete; 90% complete is enough.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: hypo.md step 4
- notes/items/gh-mmaaz-git-agentic-pbt.md: hypo.md input-domain rule; callers are read to learn implicit preconditions
- notes/items/arxiv-org-abs-2610-34487.md: Agentic-PBT prompt hypo.md, part 3; not ablated
- notes/items/red-anthropic-com-2026-property-based-testing.md: the hypo command strategy guidance; unmeasured

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
- 2026-11-16 b55: Sources line added, from the agentic-pbt repo note
- 2026-11-16 m-b55: merged in sound-over-complete-generators (b56, the same hypo.md rule to prefer sound input generators to complete ones); its Sources line moved here and its attachment to measure-checker-on-a-panel
- 2026-11-16 m-b55: merged in sound-inputs-before-complete (b58, the same hypo.md strategy guidance, from the Anthropic red team post); its Sources line moved here
