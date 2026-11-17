---
name: A five-item smoke test swung from 21% to 64% on the same logic
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
The same agent logic scored 21-64% on a 5-requirement smoke test; on 63 requirements its default scored 13.5, 11.3 and 11.3% over three runs (sd 1.3), so gaps under about 2.5 points were treated as noise.

## Sources
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: mid-project report; Llama 3.1 8B 4-bit; 3 runs of the default only

## History
- 2026-11-17 b105: created from the Requirements-as-the-Oracle repo study
