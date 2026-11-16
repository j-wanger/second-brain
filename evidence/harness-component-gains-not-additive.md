---
name: Harness component gains did not add up, and prompt prose regressed
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Swapping in one evolved component at a time scored memory 75.3, tools 73.0, middleware 71.9 and system prompt 67.4, the only regression; the single gains summed to +11.1 against +7.3 for the full harness.

## Sources
- notes/items/arxiv-org-abs-2604-25850.md: Agentic Harness Engineering; single seed; the evolved harness is five memory lines plus a 525-line regex middleware injecting hints after events; tools also gained (73.0), and middleware alone gained least (71.9)
- notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md: the AHE repo study restates Table 3

## History
- 2026-11-16 b17: created from Agentic Harness Engineering
- 2026-11-16 f-b17: Sources gloss corrected (verifier b17: middleware alone gained least and tools gained more, so the gains did not sit in middleware and memory)
- 2026-11-16 b21: Sources line from the AHE repo; statement unchanged
