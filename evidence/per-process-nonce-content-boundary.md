---
name: "Fence page content with a per-process random nonce and its origin"
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Wrap every piece of page-derived output in boundary markers carrying a per-process nonce from a secure random source and the page's origin, so page content cannot predict or forge the end marker; process ids or timestamps are readable by pages.

## Sources
- sources/repos/vercel-labs__agent-browser.md: cli/src/output.rs; AGENT_BROWSER_PAGE_CONTENT markers (unmeasured)

## History
- 2026-11-18 b162: created from the agent-browser repo study; a random per-process nonce for tool output, beside the judge-marker and hashed-nonce variants
