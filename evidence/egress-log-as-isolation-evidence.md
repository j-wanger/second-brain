---
name: Keep the egress proxy's request log as isolation evidence
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Where isolation matters, log allowed and blocked requests (host, method, path without query, status, names of injected secrets, never values). With only the model host allowed, a clean log is evidence, not proof, of no other fetch.

## Sources
- notes/items/gh-antfu-dev-container.md: the broker's request log; the isolation-evidence use is the note's proposal, unmeasured
- notes/items/gh-eunomia-bpf-agentsight.md: for egress evidence only hostnames are needed; captured TLS payloads carry API keys and add nothing to a contamination verdict (the note's judgement)
- notes/items/gh-mitmproxy-mitmproxy.md: the note proposes a mitmdump sidecar as the container's only route out, blocking every host but the model API and saving every flow; the grader checks hosts are allowlisted and the blocked count is zero (not run); pass the model API host through un-intercepted, since its flows would hold the API key and full prompts

## History
- 2026-11-16 b20: created from antfu/dev-container
- 2026-11-17 b77: Sources line from AgentSight
- 2026-11-17 b77: Sources line from mitmproxy
- 2026-11-17 f-b77: mitmproxy Sources line gets the log-hosts-not-payloads point (verifier b77, log 11880), moved from keep-private-values-out-of-context
- 2026-11-27 evaluation closeout: statement revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
