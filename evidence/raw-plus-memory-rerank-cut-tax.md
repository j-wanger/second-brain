---
name: Retrieving raw history beside memory cut memory tax
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
Retrieving from raw history alongside memory and reranking both jointly raised LongMemEval-s accuracy for three memory systems: SimpleMem 73.6 to 82.8 (tax 12.0 to 5.2), MemoryOS 73.4 to 76.4, Mem-T 75.0 to 80.0.

## Sources
- sources/repos/hexuan21__MemoryTax.md: project page proof of concept (src-aug); Qwen3.6 backbone only, three systems

## History
- 2026-11-17 b131: created from the Memory Tax repo study
- 2026-11-19 b168: attached to memory-must-beat-raw-history as evidence+ (promotion pass): memory alone carried a tax against raw history that adding raw retrieval back reduced
- 2026-11-19 f-b168: verifier b168 (log 22426): detached from memory-must-beat-raw-history: neither arm sends the raw history whole; it compares memory with memory plus raw retrieval, raw-value-summary-key's claim
