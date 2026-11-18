---
name: An agent's login token carried far more than inference
kind: finding
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: evidence+}
---
A probe found the login token a coding agent runs on carries session, tool-server, file-upload and profile scopes besides inference, so a contained agent holding it could read and message other cloud sessions through an allowed host.

## Sources
- sources/repos/enes-alatas__spool.md: two probes on 2026-10-18, CLI 2.1.302, ADR-0058; with nonessential traffic disabled the CLI made no direct calls past the base URL

## History
- 2026-11-17 b123: created from the spool repo study
