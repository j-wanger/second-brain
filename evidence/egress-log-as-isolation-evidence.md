---
name: Keep the egress proxy's request log as isolation evidence
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Log every allowed or blocked request as one JSON line (host, method, path without query, status, secrets injected). With an allowlist of only the model host, a log showing no other host shows the run fetched nothing else.

## Sources
- notes/items/gh-antfu-dev-container.md: the broker's request log; the isolation-evidence use is the note's proposal, unmeasured
- notes/items/gh-eunomia-bpf-agentsight.md: for egress evidence only hostnames are needed; captured TLS payloads carry API keys and add nothing to a contamination verdict (the note's judgement)
- notes/items/gh-mitmproxy-mitmproxy.md: the note proposes a mitmdump sidecar as the container's only route out, blocking every host but the model API and saving every flow; the grader checks hosts are allowlisted and the blocked count is zero (not run); pass the model API host through un-intercepted, since its flows would hold the API key and full prompts

## History
- 2026-11-16 b20: created from antfu/dev-container
- 2026-11-17 b77: Sources line from AgentSight
- 2026-11-17 b77: Sources line from mitmproxy
- 2026-11-17 f-b77: mitmproxy Sources line gets the log-hosts-not-payloads point (verifier b77, log 11880), moved from keep-private-values-out-of-context
