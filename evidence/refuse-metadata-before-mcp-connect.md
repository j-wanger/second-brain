---
name: Refuse link-local and metadata addresses before connecting to a remote server
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Before connecting to a configured remote tool server, resolve its host and refuse link-local and cloud-metadata addresses, following no redirects; because the transport resolves again on connect, a DNS-rebinding window remains.

## Sources
- sources/repos/snyk__agent-scan.md: src/agent_scan/mcp_client.py; loopback and private ranges are deliberately allowed (unmeasured)

## History
- 2026-11-18 b157: created from the Snyk agent-scan repo study
