---
name: A compact agent reporter used several times fewer tokens
status: dropped
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
On 212 clones, a compact reporter for agents took about 2,800 tokens against about 23,000 for the console reporter, 8x fewer; a second document reports about 1,100 against 5,400, 79% fewer.

## Sources
- sources/repos/kucherenko__jscpd.md: BENCHMARK.md and docs/ai-ready.md; estimated tokens, tokenizer not named, the two documents disagree on counts and file count

## History
- 2026-11-18 b136: created from the jscpd repo study
- 2026-11-18 f-b136: dropped (verifier b136, log 18701): the b57 note line on tool-interface-is-context already holds the same benchmark claim; one outcome kept
