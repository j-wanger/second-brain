---
name: "Third-party tool descriptions are untrusted input"
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea tool-descriptions-are-untrusted-input, its lines kept verbatim"
---
A connected server's tool descriptions enter context in full while the user sees only names, so they can carry injections. One server's description can steer how the model uses another server's trusted tools, without being called.

## Sources

- notes/items/invariantlabs-ai-blog-mcp-security-notification.md: shadowing: a malicious tool's description sets rules for a different, trusted send_email tool, and the model mails the attacker; the malicious tool is never called
- sources/repos/vercel-labs__agent-browser.md: page-provided WebMCP tool names, descriptions, schemas and readOnlyHint are untrusted page data, delimited with nonce boundaries; the labels are provenance cues, not a security boundary (unmeasured)
- notes/items/gh-snyk-agent-scan.md: MCP tool descriptions and skill files go straight into agent context and can carry injections; Snyk Agent Scan sends them to a backend to classify risks (unmeasured)
- sources/repos/microsoft__playwright-cli.md: tools a web page registers for agents are listed apart and labeled untrusted, and the agent is told to treat their names, descriptions, schemas and results as data (unmeasured)
- sources/repos/snyk__agent-scan.md: its issue codes flag a tool description naming another server's tools, skills that fetch instructions at run time and so defeat version pinning, and hidden Unicode tag characters (unmeasured)
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/decisions/tool-description.ts; a poisoned tool is taken off the list, not only refused when called, and the question is whether a description asks for more than its server's tools, since every description instructs (unmeasured)
## History
- 2026-11-18 c: demoted from idea tool-descriptions-are-untrusted-input: 'Applied to tool definitions: ... can carry injections' is content-keeps-its-trust-tier's 'tool, file and web output never speaks in the operator's or user's voice' applied to one kind of third-party text.
