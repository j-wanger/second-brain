---
name: Redact configured secrets from every reply and file the model sees
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Pass every text reply and every file written for the model through redaction of configured secret values, and render generated code with each secret's name in place of its value.

## Sources
- sources/repos/microsoft__playwright-cli-upstream-src.md: backend_response.ts redactSecrets and substituteSecrets (unmeasured)
- sources/repos/microsoft__playwright-mcp.md: config.d.ts; configured secrets and named URL parameters are replaced in tool responses; the maintainers call it a convenience, easily worked around, not a security feature (unmeasured)

## History
- 2026-11-18 b142: created from the Playwright backend excerpt
- 2026-11-18 b142: Sources line from the playwright-mcp repo study; statement unchanged
