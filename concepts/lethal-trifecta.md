---
name: An agent with private data, untrusted input and a way out can be made to leak
aliases: [lethal trifecta, prompt injection exfiltration]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
  - {hub: agent-changes-what-steers-it, role: also}
relations:
  - {to: fixed-boundary-over-approvals, type: overlaps, why: "shared: an injected agent is contained by cutting its way out; differs: that one holds the cut as a fixed boundary instead of per-action approval"}
  - {to: agent-writable-state-is-attack-surface, type: overlaps, why: "shared: text an attacker influences steers the agent; differs: there it persists in state and acts in later sessions, here it acts in the same session through an outbound channel"}
  - {to: write-provenance-gate, type: supports, why: "both treat untrusted text as unable to command the agent"}
  - {to: untrusted-input-cannot-choose-actions, type: overlaps, why: "shared: models cannot separate instructions from data, so design must hold; differs: this one removes a leg to stop leaks, that one constrains what read input can trigger"}
  - {to: authorize-tool-calls-as-a-set, type: overlaps, why: "shared: harm comes from a combination of capabilities each allowed alone; differs: this one is about an agent's standing capabilities, that one checks the calls of one batch together"}
---
An agent that can read private data, reads content an attacker can influence, and can send data out can be made to leak that data, since models cannot separate instructions from data. Remove one of the three.

## Implementations
- bound: notes/items/simonwillison-net-2025-jun-16-the-lethal-trifecta.md: it covers data theft only; an injected agent with write access can delete files or poison tests without sending anything out
- bound: notes/items/gh-earendil-works-pi.md: an agent that needs network for its model provider keeps an outbound channel, so a container alone cannot prove generated code stayed offline
- bound: notes/items/ai-meta-com-blog-practical-ai-agent-security.md: Willison disputed calling untrusted input plus state change "safe", since it can do harm without private data; Meta changed the label to "lower risk"
- notes/items/gh-earendil-works-gondolin.md: sandbox egress defaults to any public host when no allowlist is given, so every use must set one or the outbound channel stays open (the case to avoid)
- notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md: agents run in a pre-warmed box with no production data and no open internet, so they run with full permissions and no prompts (unmeasured)
- notes/items/blog-gitguardian-com-the-nx-s1ngularity-attack-inside-the-credential-leak.md: in the Nx attack, a postinstall script ran the agent CLIs with checks off to search home for secrets; build code is attacker-controlled, so the agent container holds only one scoped key (unmeasured)
- notes/items/anthropic-com-engineering-equipping-agents-for-the-real-world-with-agent-skills.md: a third-party skill is attacker-influenced content that carries code and instructions that can exfiltrate data, so it is not imported into isolated runs (unmeasured)
- notes/items/gh-pi-pod-pipod.md: empty egress allowlist with policy drop; each credential mapped only to its hosts (unmeasured)
- +21 more like these: notes/items/simonwillison-net-2025-jun-16-the-lethal-trifecta.md; notes/items/blog-gitguardian-com-the-nx-s1ngularity-attack-inside-the-credential-leak.md; notes/items/anthropic-com-engineering-claude-code-auto-mode.md; notes/items/docker-com-blog-why-microvms-the-architecture-behind-docker-sandboxes.md; notes/items/gh-superradcompany-microsandbox.md; notes/items/simonwillison-net-2026-jan-6-a-field-guide-to-sandboxes-for-ai.md; notes/items/ai-meta-com-blog-practical-ai-agent-security.md; sources/repos/GitGuardian__ggshield.md; sources/repos/NVIDIA__OpenShell.md; sources/repos/OpenHands__extensions.md; sources/repos/agentclientprotocol__agent-client-protocol.md; sources/repos/anthropics__claude-code-action.md; sources/repos/anthropics__claude-code-security-review.md; sources/repos/cloudflare__security-audit-skill.md; sources/repos/earendil-works__gondolin.md; sources/repos/openqodex__openqodex.md; sources/repos/snyk__agent-scan.md; sources/repos/superradcompany__microsandbox.md
- notes/items/simonwillison-net-2025-jun-16-the-lethal-trifecta.md: Willison's rule, with about fifteen real cases mostly fixed by cutting the outbound channel; a detector catching 95% of attacks is a failing grade (unmeasured)
- notes/items/blog-gitguardian-com-the-nx-s1ngularity-attack-inside-the-credential-leak.md: scanning commands for credential-looking text would not have caught it; the harmful act was a normal-looking file search driven by natural language (unmeasured)
- notes/items/anthropic-com-engineering-claude-code-auto-mode.md: a server-side probe scans tool outputs for injection and only adds a warning, a detector rather than a removed leg (unmeasured)
- notes/items/docker-com-blog-why-microvms-the-architecture-behind-docker-sandboxes.md: Docker Sandboxes send all outbound TCP through a host-side proxy, deny by default with a domain allowlist and a policy log; the default allowlist holds broad wildcards (unmeasured)
- notes/items/gh-superradcompany-microsandbox.md: all guest packets end in a user-space network stack in the host process; default egress denies private ranges, loopback, link-local, cloud metadata and the host, but still allows the whole public internet
- notes/items/simonwillison-net-2026-jan-6-a-field-guide-to-sandboxes-for-ai.md: a whole workstation VM with default-deny outbound traffic as a practical agent sandbox (a forum poster, not confident it is right)
- notes/items/ai-meta-com-blog-practical-ai-agent-security.md: Meta's Agents Rule of Two: per session hold at most two of untrusted input, access to sensitive systems or data, and changing state or communicating out; it widens the third leg past exfiltration (unmeasured)
- notes/items/ai-meta-com-blog-practical-ai-agent-security.md: when a task truly needs all three without a fresh context window, it must not run autonomously; it needs human approval or another reliable validation (unmeasured)
- notes/items/ai-meta-com-blog-practical-ai-agent-security.md: Meta's worked configurations each remove one leg: no preloaded session data in the browsing sandbox, untrusted content filtered out of the coder's context by author lineage, email sent only to trusted recipients (unmeasured)
- sources/repos/GitGuardian__ggshield.md: ggshield scans MCP and unrecognised tool arguments before the call, since they may carry secrets to external servers, and lets a policy service block MCP calls (fails open, unmeasured)
- sources/repos/NVIDIA__OpenShell.md: OpenShell's RFC 0009 adds egress content middleware that inspects, redacts or blocks request bodies after the destination is allowed, since an allowed connection can carry any payload (unmeasured)
- sources/repos/OpenHands__extensions.md: an agent driven by public issues gets only named secrets, each placed only in the environment of a command that names it, since whoever writes the issue writes the prompt (unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: the protocol's security rules treat tool and file results as data and ask agents to request permission before sending data off the machine after reading untrusted content (unmeasured)
- sources/repos/anthropics__claude-code-action.md: when untrusted users may trigger the agent, a job-scoped token that expires with the job replaces a static token, which injection could recover over repeated runs; restricting tools slows but may not stop recovery (unmeasured)
- sources/repos/anthropics__claude-code-security-review.md: a security-review agent that reads pull-request content is declared not hardened against injection and meant only for trusted pull requests, so the untrusted-input leg is removed by policy (unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: clients should not fetch agent-supplied remote URIs without user action, since a request can leak data through its URL (spec rule, unmeasured)
- sources/repos/cloudflare__security-audit-skill.md: prompt injection alone is not a finding; it counts only with a code-level boundary failure, such as reaching another principal's context or data, or a sink the requester cannot reach (unmeasured)
- sources/repos/earendil-works__gondolin.md: the docs treat the guest as adversarial with the host as the enforcement point, and warn that any allowed host can receive whatever the guest can read (unmeasured)
- sources/repos/openqodex__openqodex.md: a reviewer that reads private code and untrusted change text and can open web addresses could be talked into putting that code into a URL, so a config switch removes its web tools (unmeasured)
- sources/repos/snyk__agent-scan.md: since most agents already hold all three legs, the scanner flags each MCP server separately for untrusted content, private data access or destructive capability (unmeasured)
- sources/repos/superradcompany__microsandbox.md: hardening docs pick posture per threat model; an agent with internet gets allowlist egress, non-root and read-only mounts, and a workload with no need for the network loses it (unmeasured)

## History
- 2026-11-16 b6: created from Willison's lethal trifecta post, partial overlap with agent-writable-state-is-attack-surface; no hub's problem fits (closest agent-changes-what-steers-it); proposal untrusted-input-steers-the-agent
- 2026-11-16 f7: primary hub moved to untrusted-input-steers-the-agent (promoted f7); old hub kept as also
- 2026-11-16 b7: bounded with pi; statement unchanged
- 2026-11-16 b7: refined with Stripe's Minions posts; statement unchanged; two legs removed by the environment
- 2026-11-16 b9: adaptive-attacks-break-defenses and injection-detectors-bypassed (evidence+) attached from The Attacker Moves Second; statement unchanged
- 2026-11-16 b10: refined with the Nx s1ngularity incident analysis; malware-drove-installed-agent-clis (evidence+) and two techniques attached; statement unchanged
- 2026-11-16 f-b10: refined with Anthropic's Agent Skills post, moved from agent-writable-state-is-attack-surface (verifier b10); statement unchanged
- 2026-11-16 b15: egress-proxy-outside-sandbox (technique) attached from Anthropic's sandboxing post; overlaps relation to the new idea fixed-boundary-over-approvals; statement unchanged
- 2026-11-16 b20: Sources line on egress-proxy-outside-sandbox from antfu/dev-container; statement unchanged
- 2026-11-16 b20: strip-hidden-instruction-channels (technique) attached from the Claude Code GitHub Action; statement unchanged
- 2026-11-16 f-b20: antfu/dev-container Sources line removed from egress-proxy-outside-sandbox and strip-hidden-instruction-channels dropped (verifier b20, logs 2448 and 2459: the proxy does not match the technique, and a known-channel filter removes no leg); statement unchanged
- 2026-11-16 b22: Sources line on phase-scoped-network from the METR Task Standard; statement unchanged
- 2026-11-16 b22: bind-egress-to-binary (technique) attached from OpenShell; statement unchanged
- 2026-11-16 b23: refined with pipod; Nx line shortened for room, content kept; statement unchanged
- 2026-11-16 b41: refined with the Claude Code auto mode post; statement unchanged
- 2026-11-16 b55: overlaps relation added to untrusted-input-cannot-choose-actions (new, design-patterns paper); statement unchanged
- 2026-11-16 f-b54: refined with Docker Sandboxes' egress proxy, moved from egress-proxy-outside-sandbox (verifier b54, log 8136); statement unchanged
- 2026-11-16 b63: refined with Gondolin; statement unchanged
- 2026-11-17 b78: refined with microsandbox; statement unchanged
- 2026-11-17 b78: refined with Willison's sandbox field guide post; statement unchanged
- 2026-11-17 b83: refined with Meta's Agents Rule of Two; one-way-capability-switch and audit-each-profile-for-two-of-three (technique) attached; statement unchanged
- 2026-11-17 f-b83: Implementations line from Meta's agent security post, moved from untrusted-input-isolation-patterns (verifier b83, log 12711); statement unchanged
- 2026-11-17 b94: refined with the ggshield AI-hook repo note; statement unchanged
- 2026-11-17 b100: refined with the OpenShell repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands issue-to-PR skill; statement unchanged
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
- 2026-11-17 b113: refined with the claude-code-action repository; statement unchanged
- 2026-11-17 b113: refined with the claude-code-security-review repository; statement unchanged
- 2026-11-17 f-b111: second Implementations line from the Agent Client Protocol repo study (verifier b111, missed item): the URL-fetch exfiltration path; statement unchanged
- 2026-11-17 b119: refined with the security-audit-skill repo study; statement unchanged
- 2026-11-17 b122: refined with the Gondolin repo note; statement unchanged
- 2026-11-17 f-b123: overlaps relation to authorize-tool-calls-as-a-set added (verifier b123, log 17184); statement unchanged
- 2026-11-18 b147: refined with the OpenQodex repo study; statement unchanged
- 2026-11-18 b157: refined with the Snyk agent-scan repo study; statement unchanged
- 2026-11-18 b158: microsandbox default-egress line added; statement unchanged
- 2026-11-18 b158: microsandbox posture line added; statement unchanged
- 2026-11-18 f-b158: verifier b158 (log 20969): microsandbox default Public egress line removed, since open public-internet egress removes no trifecta leg; moved to fixed-boundary-over-approvals; statement unchanged
- 2026-11-18 f-assess: dns-channel-open-under-proxy-block (evidence-) attached (assessment item 6): a proxy-cut outbound leg stayed open through DNS; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
