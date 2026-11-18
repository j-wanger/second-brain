---
name: "Fit a simulated user's retries inside the tool timeout, then answer with a default"
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Fit a simulated user's model call inside the 30s tool timeout with 3 attempts of 8s each; if all fail, the user answers that the agent should proceed with a reasonable default instead of returning an error.

## Sources
- sources/repos/scaleapi__lhaw.md: LHAW mcp_tools/mcp_server.py; unmeasured

## History
- 2026-11-18 b154: created from the LHAW repo study
