---
name: In one multi-agent coding system, four agents beat two on speed but lost accuracy, and swapping shared context for direct messages cost the most accuracy with one model (GPT-6-Astra)
kind: finding
attached_to:
  - {to: cap-parallel-agents-at-the-constraint, as: mixed}
  - {to: shared-work-view-carries-coordination, as: evidence+}
---
With shared append-only context and a claim queue, n=4 agents gave the largest speedups (2.05× and 2.49×) but lost 3–4 accuracy points against n=2; swapping shared context for direct messaging caused the largest accuracy drop with GPT-6-Astra (−3.0 points).

## Sources
- sources/web/arxiv-2606-10662.md: small task sets (such as 10 Terminal-Bench tasks), n of only 2 or 4, three runs each; the authors attribute the n=4 accuracy loss to each agent still submitting a complete solution; cost per task was higher in some settings

## History
- 2026-11-24 b184: created; mixed on cap-parallel-agents-at-the-constraint (more lanes lost accuracy with no scarce shared resource named, a reason to cap the idea does not state); evidence+ on shared-work-view-carries-coordination (messages in place of the shared view lost the most accuracy)
- 2026-11-24 f-b184: verifier b184: name limits the direct-messaging accuracy drop to GPT-6-Astra, as the statement and source do
