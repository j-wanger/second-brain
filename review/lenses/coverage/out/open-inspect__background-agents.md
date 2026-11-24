---
repo: open-inspect__background-agents
lens: coverage
---
## Items

### technique: OpenInspect starts warming a sandbox when the user starts typing a prompt, so it may be ready at send; the warm is skipped if a sandbox is connected or spawning, and changing target or model retires the old warm-up
file: `docs/HOW_IT_WORKS.md`
> To minimize perceived latency, sandboxes warm proactively:
>
> - When you start typing a prompt, the control plane begins warming a sandbox
> - By the time you hit enter, the sandbox may already be ready
file: `packages/control-plane/src/sandbox/lifecycle/decisions.ts`
> export function evaluateWarmDecision(state: WarmState): WarmAction {
>   if (state.hasActiveWebSocket) {
>     return { action: "skip", reason: "sandbox already connected" };
>   }
>
>   if (state.isSpawningInMemory) {
>     return { action: "skip", reason: "already spawning" };
>   }
file: `packages/docs/content/docs/sessions/lifecycle-and-statuses.mdx`
> Changing the target or model starts a new warm-up and retires the previous one.
decision: harness-engineering/10 (mechanism): Extends 'start pre-turn work at arrival' earlier, to the first sign a message is coming, so the wait counted from send shrinks.
