---
name: Third-party tool descriptions are untrusted input
aliases: [tool poisoning, tool shadowing]
kind: principle
parent: content-keeps-its-trust-tier
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: lethal-trifecta, type: supports, why: "a connected server's descriptions are attacker-influenced content that is in context before any task starts"}
  - {to: vet-skill-by-full-content, type: overlaps, why: "shared: third-party agent tooling text can carry an attack; differs: this one is the description entering context, that one a payload in a skill's body or files that a description check never sees"}
status: dropped
demoted_to: tool-descriptions-are-untrusted-input
---
Applied to tool definitions: a connected server's tool descriptions enter context in full while the user sees only names, so they can carry injections. One server's description can steer how the model uses another server's trusted tools, without being called.

## Implementations
- notes/items/invariantlabs-ai-blog-mcp-security-notification.md: shadowing: a malicious tool's description sets rules for a different, trusted send_email tool, and the model mails the attacker; the malicious tool is never called
- notes/items/gh-snyk-agent-scan.md: MCP tool descriptions and skill files go straight into agent context and can carry injections; Snyk Agent Scan sends them to a backend to classify risks (unmeasured)
- sources/repos/microsoft__playwright-cli.md: tools a web page registers for agents are listed apart and labeled untrusted, and the agent is told to treat their names, descriptions, schemas and results as data (unmeasured)
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/decisions/tool-description.ts; a poisoned tool is taken off the list, not only refused when called, and the question is whether a description asks for more than its server's tools, since every description instructs (unmeasured)
- sources/repos/snyk__agent-scan.md: its issue codes flag a tool description naming another server's tools, skills that fetch instructions at run time and so defeat version pinning, and hidden Unicode tag characters (unmeasured)
- sources/repos/vercel-labs__agent-browser.md: page-provided WebMCP tool names, descriptions, schemas and readOnlyHint are untrusted page data, delimited with nonce boundaries; the labels are provenance cues, not a security boundary (unmeasured)

## History
- 2026-11-17 b69: created from Invariant Labs' MCP tool-poisoning post, as a child of content-keeps-its-trust-tier: it adds that tool definitions are such content, shown to the user only as names, and act across servers; the Snyk Agent Scan line moved here from the parent
- 2026-11-17 b124: refined with the AgentSight repo study; statement unchanged
- 2026-11-17 f-b124: AgentSight line moved to grade-by-world-evidence (verifier b124, log 17277): checking a tool's claimed behaviour against observed behaviour is grading by world evidence, not a description carrying injections; statement unchanged
- 2026-11-17 b132: refined with the mcp-injection-experiments repository; statement unchanged
- 2026-11-18 f-b132: invariantlabs-ai__mcp-injection-experiments line removed (verifier b132, log 18299): the log's own why says it is the code behind the existing blog line; the same demo is listed twice
- 2026-11-18 b142: refined with the playwright-cli repo study; statement unchanged
- 2026-11-18 b147: bounded-scan-of-remote-tool-descriptions (technique) attached from the OpenClaw repo study; statement unchanged
- 2026-11-18 b151: Implementations line from the mu repo study; statement unchanged
- 2026-11-18 f-b150: overlaps relation to vet-skill-by-full-content (verifier b150, log 20059); statement unchanged
- 2026-11-18 b157: refined with the Snyk agent-scan repo study; statement unchanged
- 2026-11-18 b162: refined with the agent-browser repo study; statement unchanged
- 2026-11-18 f-b157: verifier b157 (log 20863): snyk agent-scan repo line removed: notes/items/gh-snyk-agent-scan.md already holds the same repository's claim on this idea, and a second study of one repository is not a second source; statement unchanged
- 2026-11-18 c: demoted to technique tool-descriptions-are-untrusted-input on content-keeps-its-trust-tier: 'Applied to tool definitions: ... can carry injections' is content-keeps-its-trust-tier's 'tool, file and web output never speaks in the operator's or user's voice' applied to one kind of third-party text.
