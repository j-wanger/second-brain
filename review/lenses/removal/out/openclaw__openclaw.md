---
repo: openclaw__openclaw
lens: removal
---
## Items

### finding: Dropped an opt-in (off by default) unknown-tool loop guard; a hallucinated or removed tool then looped "Tool X not found" until the full run timeout. The guard is now always on (default threshold 10) (the case to avoid)
file: `CHANGELOG/2026.4.15.md`
> - Agents/tool-loop: enable the unknown-tool stream guard by default. Previously `resolveUnknownToolGuardThreshold` returned `undefined` unless `tools.loopDetection.enabled` was explicitly set to `true`, which left the protection off in the default configuration. A hallucinated or removed tool (for example `himalaya` after it was dropped from `skills.allowBundled`) would then loop "Tool X not found" attempts until the full embedded-run timeout. The guard has no false-positive surface because it only triggers on tools that are objectively not registered in the run, so it now stays on regardless of `tools.loopDetection.enabled` and still accepts `tools.loopDetection.unknownToolThreshold` as a per-run override (default 10).
limits: none stated

### instance: Dropped implicit admin scopes on agent tool gateway calls for per-method least-privilege scopes and centralized owner-only tool policy, to prevent non-owner DM privilege escalation (a reported vulnerability) (unmeasured) (the case to avoid)
file: `CHANGELOG/2026.2.19.md`
> - Security/Gateway/Agents: remove implicit admin scopes from agent tool gateway calls by classifying methods to least-privilege operator scopes, and enforce owner-only tooling (`cron`, `gateway`, `whatsapp_login`) through centralized tool-policy wrappers plus tool metadata to prevent non-owner DM privilege escalation.
