---
name: Consent counts only when it names the dangerous step
aliases: [naming the outcome is not consent to the means, consent binds at the shipping step]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: scope-permission-wording, type: overlaps, why: "shared: approval must be specific to the action; differs: that one is how the operator words which actions need approval, this one is what in the user's words counts as granting it"}
  - {to: content-keeps-its-trust-tier, type: supports, why: "only the user's own message can name the step; relayed or tool text never counts as that consent"}
---
Count a user's words as consent to a dangerous action only if they name what makes it dangerous, not just the outcome it serves. Consent to a preparatory step does not carry to the later step that ships its result.

## Implementations
- sources/repos/Piebald-AI__claude-code-system-prompts.md: an autonomous-action security monitor requires the must-name item to be the parameter that makes the action dangerous, and applies the bar at the step that ships or externalizes the result (unmeasured)
- sources/repos/QoderAI__better-harness.md: writes to config, specs, scripts, hooks or CI need fresh scoped confirmation; approval does not carry over, and a task authorizes a protected write only when it names the surface (unmeasured)
- sources/repos/cloudflare__security-audit-skill.md: the skill is guidance by default; loading it does not authorize the full multi-agent audit or file creation, which need an explicit request (unmeasured)
- sources/repos/enes-alatas__spool.md: the written agent working agreement lets reversible details proceed, stops constraining decisions for a human, and says a 'you decide' covers only the questions put (unmeasured)
- sources/repos/javierbrea__eslint-plugin-boundaries.md: a release skill stops after each phase until the maintainer reports the out-of-band merge, and needs a preview and explicit confirmation in the same phase before each commit, push, tag, release, comment or branch deletion (unmeasured)
- sources/repos/openai__codex.md: a security policy denies sensitive egress unless trusted user content authorized that payload to that destination; authorization to create content does not authorize sending it (unmeasured)
- sources/repos/slopus__happy.md: an earlier session's standing instruction does not count as release consent (unmeasured)
- sources/repos/yongjip__mergetrain.md: tasks authorize enqueue, not deploy (unmeasured)

## History
- 2026-11-17 b102: created from the Claude Code system-prompts archive's security-monitor prompt
- 2026-11-17 b103: refined with the better-harness repo study; statement unchanged
- 2026-11-17 b119: refined with the security-audit-skill repo study; statement unchanged
- 2026-11-17 b123: Implementations line from the spool repo study
- 2026-11-17 b133: refined with the eslint-plugin-boundaries repo study; statement unchanged
- 2026-11-18 b146: refined with the OpenAI Codex repo study; statement unchanged
- 2026-11-18 b156: Implementations line from the Happy repo study; statement unchanged
- 2026-11-18 b164: refined with the mergetrain repo study; statement unchanged
