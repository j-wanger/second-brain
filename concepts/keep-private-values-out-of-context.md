---
name: Keep private values out of the agent's context
aliases: [context-borne leak, identity in context]
kind: principle
parent: null
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: lethal-trifecta, type: overlaps, why: "shared: private data in reach of an agent with a way out leaks; differs: here no attacker is needed, the agent's own tool use carries it out"}
  - {to: enforce-advice-at-action-points, type: supports, why: "a rule against using the value relies on compliance; the check at the tool boundary does not"}
---
A private value in an agent's context can surface in its tool calls, such as commit metadata or request headers, with no attacker involved. Keep it out: the owner inspects such values, and guards print fixed messages, never the value.

## Implementations
- notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md: a coding agent's context carried the signed-in account email with "authorship" named as an allowed use; users report commits made with it and the address sent in a request header (the case to avoid)
- notes/items/docs-github-com-en-account-and-profile-how-tos-email-preferences-blocking-comman.md: a leak hook prints counts only, never the matched email or name, so the check does not leak into its own output (unmeasured)
- notes/items/gh-awslabs-git-secrets.md: a scanner prints matched lines to stderr, putting the secret into agent transcripts and CI logs (the case to avoid)
- notes/items/gh-awslabs-git-secrets.md: a guard that commits unsalted digests of short private words leaves them recoverable by hashing every candidate (inferred, the case to avoid)
- notes/items/gh-binwiederhier-ntfy.md: a free notification topic is readable by anyone who knows its name, so messages carry a name and state only and the topic URL stays out of the repo (unmeasured)
- notes/items/gh-jennyzzt-dgm.md: provider API keys pass as environment variables into the container where self-modified code runs; a proxy or scoped key would keep them out (the case to avoid)
- +4 more like these: notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md (env allowlist drops API keys); notes/items/gh-openai-symphony.md (adapters hold credentials; reference setup inherits all env: avoid); notes/items/gh-openhands-openhands.md (model key inside, open egress; avoid); notes/items/heal-dev-verification-harness.md (leak-scan recorded fixtures; the note's warning, not Heal's practice)
- +3 more like these: notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md (env allowlist drops API keys); notes/items/gh-openai-symphony.md (adapters hold credentials; reference setup inherits all env: avoid); notes/items/gh-openhands-openhands.md (model key inside, open egress; avoid)
- notes/items/gh-lemonadesaltbagel-veil.md: audit lines name the token, never the value
- notes/items/gh-re-cinq-shift-log.md: writes the absolute project path, which carries the home folder name, and full unredacted transcripts, and pushes them automatically (the case to avoid)
- notes/items/gh-trufflesecurity-trufflehog.md: verifying found credentials in a hook sends them to provider APIs over the network (the case to avoid)
- notes/items/gh-uw-syfi-tracelab.md: the sanitizer's default pseudonym seed is a public constant, so pseudonyms are repeatable for anyone holding the originals (inferred; the case to avoid)
- notes/items/gh-earendil-works-gondolin.md: a random placeholder per secret sits in the sandbox env, and the host swaps in the real value only on requests to that secret's allowed hosts, so the agent never sees the key
- notes/items/gh-nolabs-ai-nono.md: a local proxy with domain allow and deny lists injects credentials, so the agent sees a placeholder token, not the real key
- notes/items/gh-smol-machines-smolvm.md: the guest gets a placeholder env var and the host swaps in the real secret only in HTTPS headers to allowed hosts, so the key never enters the VM or a checkpoint
- notes/items/anthropic-com-engineering-managed-agents.md: credentials never enter the sandbox; a git token sets the remote at clone time, and MCP calls go through a proxy that pulls OAuth tokens from a vault (no attack test)
- notes/items/docs-datalad-org-en-stable-generated-man-datalad-run-html.md: datalad lists every field of its run record and stores the working directory relative, only when inside the dataset, "to not leak information" (unmeasured)
- notes/items/gh-betterleaks-betterleaks.md: a secret scanner prints found secrets in clear unless told to redact, so its output copies them wherever it is logged (the note's inference)
- notes/items/code-claude-com-docs-en-monitoring-usage.md: agent telemetry events carry the user's email and, with tool details on, full commands, so its output stays out of public repositories (unmeasured)
- notes/items/gh-gitleaks-gitleaks.md: an exit scan is only a check, since split or encrypted keys pass it; no secret visible to the agent, or a short-lived scoped key, is the boundary, and a refusal never echoes the secret (unmeasured)
- notes/items/gh-yamadashy-repomix.md: Repomix runs a secret scan before packing files into context and drops flagged files (unmeasured)
- notes/items/gh-superradcompany-microsandbox.md: the guest sees only a placeholder key; a host proxy checks SNI against an allow list and pins the IP before swapping in the real key, and blocks and logs a placeholder sent elsewhere
- notes/items/anthropic-com-research-code-execution-with-mcp.md: the MCP client swaps personal data for tokens such as [EMAIL_1] before the model sees it and restores real values when data moves to the next tool (unmeasured)
- notes/items/anthropic-com-research-code-execution-with-mcp.md: Cloudflare Code Mode runs each snippet in a fresh isolate with no network, reaches tools through bindings, and keeps credentials in the supervisor (unmeasured)
- notes/items/agent-trace-dev.md: Agent Trace's reference hook stores file:// transcript URLs and raw shell commands in records; home paths carry the username and commands can carry tokens (the case to avoid)
- sources/repos/AlexITC__expense-tracker.md: the expense tracker runs a code check on branch commit messages beside its model reviewers, flagging any that leak the agent session link or refer to the conversation (unmeasured)
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: an opt-in session-bound identity lets a session act as agents it created without a registration token in the model-visible transcript (unmeasured)
- sources/repos/GitGuardian__ggshield.md: on a blocked prompt the hook asks the agent to suppress the original prompt, which it would otherwise append to the block message, and censors matches in messages (unmeasured)
- sources/repos/anthropics__claude-code-action.md: everything the agent posts to a public surface (comments, error details, turn logs) passes through vendor-agnostic credential redaction (unmeasured)
- sources/repos/betterleaks__betterleaks.md: a secret scanner's model check sends the provider only an obfuscated candidate; context and paths stay in local filters (unmeasured)
- sources/repos/cyrusagents__cyrus.md: the changelog says subprocess credentials are scrubbed, but the session code overlays the full parent environment with the scrub flag off (the case to avoid, unmeasured)
- sources/repos/e2b-dev__E2B.md: a shipped agent skill says never print secret values, read only the needed variables, and never source .env as shell code or take keys from redacted JSON (unmeasured)
- sources/repos/e2b-dev__E2B.md: SDK network rules hold placeholder strings that the egress proxy swaps for a freshly minted named token per request, as in credentials-held-by-proxy; an unregistered name throws client-side (unmeasured)
- sources/repos/earendil-works__gondolin.md: the guest sees only random placeholders; the host swaps real values into outbound headers, decoding Basic auth, only for each secret's allowed hosts (unmeasured)

## History
- 2026-11-16 b7: created from the Aident post on agent git identity; no hub's problem fits (closest untrusted-input-steers-the-agent, which needs attacker text); agent-email-leaks attached
- 2026-11-16 b9: refined with the GitHub email push-block note; statement unchanged
- 2026-11-16 b9: refined with the git-secrets note; statement unchanged; local-pattern-provider attached
- 2026-11-16 b12: refined with ntfy; statement unchanged
- 2026-11-16 b14: reviewer-without-secrets (technique) attached from OpenQodex; statement unchanged
- 2026-11-16 b15: credentials-held-by-proxy (technique) attached from Anthropic's sandboxing post; statement unchanged
- 2026-11-16 b20: Sources line on credentials-held-by-proxy from antfu/dev-container; statement unchanged
- 2026-11-16 b21: private-config-for-agent-cli (technique) attached from LiteLLM; statement unchanged
- 2026-11-16 b21: refined with the DGM repo; statement unchanged
- 2026-11-16 b22: refined with lgtm-agent-eval-harness; statement unchanged
- 2026-11-16 b22: internal-network-key-gateway (technique) attached from a personal chat-agent repo; statement unchanged
- 2026-11-16 b22: Sources line on credentials-held-by-proxy from OpenShell; statement unchanged
- 2026-11-16 b22: refined with Symphony (adapters, and its high-trust reference setup as the case to avoid); the lgtm and Symphony lines folded into a counted line for room; statement unchanged
- 2026-11-16 b22: refined with OpenHands (counted line); statement unchanged
- 2026-11-16 f-b21: private-config-for-agent-cli detached (verifier b21: the key stays in the agent's environment, so it is not kept out of context); statement unchanged
- 2026-11-16 b25: refined with SWE-agent trajectories (counted line, the case to avoid; Symphony gloss shortened for room); statement unchanged
- 2026-11-16 f-b25: SWE-agent trajectories entry removed from the counted line (verifier b25, log 3115): the harness writes the login name into record paths, never into the agent's context; count 4 to 3; statement unchanged
- 2026-11-16 b40: refined with Seroter's agent-artifact sharing post (counted line); statement unchanged
- 2026-11-16 m-b39: restored 1 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 m-b39: b40 lane count line folded into the existing count line (+3 to +4); statement unchanged
- 2026-11-16 b43: match-identity-terms-by-digest attached from ChromiumOS repohooks; statement unchanged
- 2026-11-16 f-b40: entry from seroter-com-2026-07-22-how-to-share-agentic-coding-artifacts-with-your-teammates removed (verifier b40, log 5751): the leak-scan gap is about a project's tool, held as an applies line; statement unchanged
- 2026-11-16 b48: refined with Heal's verification-harness post, folded into the count line (+3 to +4); statement unchanged
- 2026-11-16 f-b46: veil audit-line instance added (verifier b46, log 6670), moved from pseudonymize-private-values-in-requests; statement unchanged
- 2026-11-16 f-b47: refined with the shift-log study (verifier b47, log 6943: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b47: refined with TruffleHog (verifier b47, log 7026: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b47: refined with TraceLab (verifier b47, log 7036: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b48: heal-dev-verification-harness count entry marked as the note's warning, not Heal's practice (verifier b48, log 7088); statement unchanged
- 2026-11-16 b63: agent-coauthored-commits-secret-rate (evidence+) attached from GitGuardian's 2026 report; statement unchanged
- 2026-11-16 b63: refined with Gondolin; statement unchanged
- 2026-11-16 b63: refined with nono; statement unchanged
- 2026-11-16 b63: refined with smolvm; statement unchanged
- 2026-11-16 b64: refined with Anthropic's Managed Agents post; statement unchanged
- 2026-11-16 b64: refined with the datalad run manual; statement unchanged
- 2026-11-16 b64: refined with the Betterleaks code study; statement unchanged
- 2026-11-16 b65: refined with Claude Code's monitoring docs; statement unchanged
- 2026-11-16 b68: refined with gitleaks; statement unchanged
- 2026-11-17 f-b63: agent-coauthored-commits-secret-rate detached (verifier b63, log 9750): the source does not show a value in an agent's context surfacing in its output; statement unchanged
- 2026-11-17 f-b64: Betterleaks line put in general words (verifier b64, log 9960): committed review texts and session notes were the note's project setup; statement unchanged
- 2026-11-17 b71: refined with Repomix; statement unchanged
- 2026-11-17 b77: refined with mitmproxy; statement unchanged
- 2026-11-17 b78: refined with microsandbox (credentials-held-by-proxy matches but is at its word cap); statement unchanged
- 2026-11-17 b80: refined with the code-execution-with-MCP post; statement unchanged
- 2026-11-17 f-b77: verifier b77 (log 11880): mitmproxy line removed; an evidence log capturing a secret is not a private value in an agent's context; moved to egress-log-as-isolation-evidence; statement unchanged
- 2026-11-17 b83: refined with the Agent Trace spec; pre-push-refuses-other-refs (technique) attached; statement unchanged
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-17 b92: refined with the mcp_agent_mail_rust repo study; statement unchanged
- 2026-11-17 b94: refined with the ggshield AI-hook repo note; statement unchanged; scan-secrets-at-three-hook-points and scan-reads-that-skip-tool-events attached
- 2026-11-17 b95: keyless-agent-budget-gateway (technique) attached from the Reef repo study; statement unchanged
- 2026-11-17 b100: refined with the OpenShell repo study; statement unchanged
- 2026-11-17 f-b100: OpenShell repo-study line removed (verifier b100, log 14435): the technique is already held as credentials-held-by-proxy with a Sources line from the same repository; one outcome per item; statement unchanged
- 2026-11-17 b113: refined with the dev-container repository; statement unchanged
- 2026-11-17 b113: refined with the claude-code-action repository; statement unchanged
- 2026-11-17 b116: handoff-from-public-messages-only (technique) attached from the Basic Memory repo note; statement unchanged
- 2026-11-17 b116: refined from the betterleaks repo note; statement unchanged
- 2026-11-17 f-b113: dev-container repository line removed (verifier b113, log 15958): placeholder brokering and its token-not-data limit are already held as the credentials-held-by-proxy Sources line and the fixed-boundary-over-approvals bound; statement unchanged
- 2026-11-17 b121: Implementations line from the Cyrus repo study; statement unchanged
- 2026-11-17 b122: refined with the E2B repo note; statement unchanged
- 2026-11-17 b122: second E2B line (proxy-swapped placeholders); credentials-held-by-proxy is at its word cap; statement unchanged
- 2026-11-17 b122: refined with the Gondolin repo note; statement unchanged
