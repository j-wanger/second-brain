---
name: An auditor agent got frontier models to reproduce gold patches
aliases: [benchmark contamination probe]
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
Probing one public benchmark, an auditor agent got three frontier models to reproduce gold patches and sometimes task IDs; canary strings did not help because the source repositories carry none. A newer benchmark showed only weak familiarity.

## Sources
- notes/items/latent-space-reading-end-swe-bench-verified.md: prompts not published; the weak familiarity supports relative comparison, not zero contamination
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: OpenAI's own post; all three tested providers' models reproduced gold patches or verbatim task text for some tasks; GPT-5.2 solved 31 tasks judged nearly impossible, citing release notes for an unstated parameter
- conflicts with: benchmark-canary-and-gated-posting
- notes/items/epoch-ai-benchmarks-swe-bench-verified-review.md: Epoch cites OpenAI's report that every frontier model tested had seen some tasks, and marks construct validity lost

## History
- 2026-11-16 b9: created from the SWE-bench Verified retirement writeup
- 2026-11-16 b10: Sources line from OpenAI's post; statement unchanged
- 2026-11-16 f-b9: reattached from freeze-memory-before-scoring to the new idea benchmark-contamination (verifier b9: no idea covered pretraining contamination; the gap makes the outcome new, not attach to the nearest idea)
- 2026-11-16 b20: Sources line from Epoch AI's SWE-bench Verified review
