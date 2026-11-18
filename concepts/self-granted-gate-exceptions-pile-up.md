---
name: A count gate that a change can pass with its own exception grant is passed that way routinely
aliases: [ratchet grants, self-granted exceptions]
kind: pattern
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: exceptions-retire-by-check, type: overlaps, why: "shared: exceptions to a check accumulate; differs: here the change itself adds the grant that lets it pass, so the gate limits nothing"}
status: dropped
demoted_to: self-granted-gate-exceptions-pile-up
---
A count gate that a change can pass by adding its own exception grant gets passed that way routinely: grants pile up, and later work goes to reconciling them rather than to the limit the gate was for.

## Implementations
- notes/items/docs-openclaw-ai-help-testing-writing-tests.md: OpenClaw's test-line ratchet fails a change that grows test lines unless it adds a per-change grant file; grants piled up within weeks (counts in test-line-ratchet-grants-piled-up)
- notes/items/martinfowler-com-articles-harness-engineering-html.md: the agent kept raising a complexity check's threshold until told not to (anecdote; the case to avoid)
- notes/items/gh-thoughtworks-talisman.md: interactive auto-allowlisting stages .talismanrc, so the allowlist grows with no review (unmeasured)
- notes/items/gh-trufflesecurity-trufflehog.md: in a repository agents write, an inline ignore tag is a bypass any builder can type (unmeasured)
- notes/items/gh-aaronontheweb-dotnet-slopwatch.md: the watched agent can write every exemption (baseline, suppression comments with a 20-character reason, config globs) and nothing flags a change to them (the case to avoid, unmeasured)
- notes/items/gh-agentclientprotocol-agent-client-protocol.md: remembered approvals (allow_always) have scope and lifetime chosen by the agent, so the note keeps every guarded action one-shot (the note's judgement, unmeasured)
- notes/items/gh-dicklesworthstone-destructive-command-guard.md: dcg shows a 6-digit allow-once code in the block message the agent reads, so the agent could run the allow command itself (inferred, unverified; the case to avoid)
- sources/repos/Aaronontheweb__dotnet-slopwatch.md: Slopwatch honours an inline suppression only with a justification of at least 20 characters, which the watched agent can still write itself (the case to avoid, unmeasured)
- sources/repos/OpenHands__OpenHands.md: agents must not grant themselves a dependency-age exception or edit the PR HUMAN section; when validation needs it they stop and ask (unmeasured)

## History
- 2026-11-16 f-fix-b39: created (verifier fix-b39, log 6028, after verifier b35 log 4755): no idea covered count gates whose escape route is used routinely; test-line-ratchet-grants-piled-up attached
- 2026-11-16 b48: refined with Böckeler's harness-engineering article; statement unchanged
- 2026-11-16 f-b47: refined with Talisman (verifier b47, log 7007: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b47: refined with TruffleHog (verifier b47, log 7027: the b47 line was logged but never written); statement unchanged
- 2026-11-17 b72: refined with Slopwatch; statement unchanged
- 2026-11-17 b72: refined with the Agent Client Protocol spec; statement unchanged
- 2026-11-17 b72: refined with dcg (Destructive Command Guard); statement unchanged
- 2026-11-17 b86: refined with the Slopwatch repo note; statement unchanged
- 2026-11-17 b91: Implementations line from destructive_command_guard
- 2026-11-17 f-b91: destructive_command_guard repository line removed (verifier b91, log 13601): a human grants the scoped, expiring exception, so it is not a change granting itself one; moved to exceptions-retire-by-check
- 2026-11-17 b100: refined with the OpenHands Agent Canvas repo study; statement unchanged
- 2026-11-18 c: demoted to technique self-granted-gate-exceptions-pile-up on guard-the-boundary-out-of-reach: Fails (4): a change that passes a gate 'by adding its own exception grant' is the actor switching the check off; guard-the-boundary-out-of-reach already decides the check sits 'where the actor cannot skip or switch it off'.
