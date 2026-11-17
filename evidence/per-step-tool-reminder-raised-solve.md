---
name: A per-step reminder to build tools beat the same instruction given once
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
  - {to: write-tools-during-the-task, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
On 50 SWE-bench Verified problems with one model, no tool creation solved 62.0%, a tool-creation prompt alone 64.0%, and the prompt plus a reminder after every step 76.0%; one run each, no interval.

## Sources
- notes/items/gh-openautocoder-live-swe-agent.md: paper Table 4; 64% vs 76% is 6 problems, and the bash-only baseline lacks an edit tool
- notes/items/arxiv-org-abs-2511-13646.md: Live-SWE-agent Table 4, Sonnet 4.5; the variance caveat is the note's

## History
- 2026-11-16 b53: created from Live-SWE-agent
- 2026-11-16 m-b51: merged in per-step-nudge-carried-tool-gain (b54): same Live-SWE-agent Table 4 finding; its Sources line and attachments (write-tools-during-the-task, ablation-ladder) moved here
- 2026-11-16 f-b53: attachment to learn-the-context-policy removed (verifier b53, log 8032): it measures runtime tool creation, held on write-tools-during-the-task
