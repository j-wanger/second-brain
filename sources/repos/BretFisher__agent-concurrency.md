---
repo: BretFisher__agent-concurrency
url: https://github.com/BretFisher/agent-concurrency
commit: fe5f51cc26b489bc4ebe6ed0a49855a425126a30
studied: 2026-11-16
files_read: [README.md, AGENTS.md, GLOSSARY.md, docs/stack-tests.md, docs/ci-methodology.md, docs/typescript-stack-prune.md, src/prune.ts, src/policy.ts]
---
A GitHub Action and documented experiments for cancelling or skipping obsolete CI runs when agents open stacked pull requests faster than CI can finish them.

## Items

### 1. instance: agent throughput outruns CI, so obsolete runs on superseded branches or lower stacked PRs should be cancelled to cut queueing and cost (unmeasured)
file: `README.md`
> Problem: Agents can create PRs and push commits faster than CI finishes. Now we have stacks, which can help you create smaller PRs, but `gh stacks` can create many PRs at a time, and leave obsolete workflow runs active across many branches. A basic testing workflow with a `pull_request` trigger will run for a new PR stack on **every** PR in the stack at the same time. A new stack with 10 PRs runs 10 concurrent copies of the same workflow, when you likely only need a single run on the "top" PR of the stack.

### 2. technique: before an automated destructive action, verify the replacement covers the work (top contains every lower head) and re-read live state right before the write; any mismatch preserves everything
file: `src/prune.ts`
> for (const lower of members.slice(0, -1)) {
>       if (!['ahead', 'identical'].includes(await api.compare(lower.head.sha, top.head.sha))) {
>         report.notes.push('The top PR does not contain every current lower head. All lower runs are preserved.'); return report;
>       }
>     }
file: `src/prune.ts`
> // Recheck after collecting jobs, before the write.
>     if (stackKey(await api.stack(stack.number)) !== stackKey(stack)) throw new Error('Stack changed; stopped further cancellation.');
>     const latest = await api.run(fresh.id);
>     const latestTop = await api.run(freshTop.id);
>     if (!sameRun(fresh, latest) || !sameRun(freshTop, latestTop) || !activeOrSuccessful(latestTop)) {
>       entry.outcome = 'not requested; run or replacement changed'; continue;
>     }

### 3. technique: bounded visibility retry (three scans, two seconds apart), then give up, preserve state and report, rather than polling indefinitely
file: `src/prune.ts`
> // Three scans, two seconds apart: bounded API visibility retry, not a scheduler.
file: `src/prune.ts`
> if (scan < 2) await wait(2000);
>   }
>   if (!replacement) { report.notes.push(`${workflow.name}: no suitable run for the current top commit after three scans; preserved. A later stacked event can retry.`); return; }

### 4. technique: automation report separates "request accepted" from confirmed outcome; acceptance of an API call is never reported as proof the effect happened
file: `AGENTS.md`
> Distinguish confirmed `cancelled`, accepted but pending, already finished, failed requests, and dry-run proposals. Never present API acceptance as proof that a run or its jobs stopped.
file: `src/prune.ts`
> // Request all cancellations before checking asynchronous outcomes.
>   for (const entry of report.entries.filter(e => e.outcome === 'accepted; pending')) {
>     try {
>       const final = await api.run(entry.run.id);
>       entry.outcome = final.status === 'completed' ? `finished: ${final.conclusion}` : 'accepted; pending';

### 5. technique: destructive automation is opt-in per target, read from a trusted pinned commit; missing, invalid or changed declarations default to "preserve"
file: `src/policy.ts`
> if (value === undefined) return {value: 'missing', detail: 'No workflow-level opt-in; preserved.'};
>   if (value === 'yes') return {value, detail: 'Explicit workflow-level opt-in.'};
>   if (value === 'no') return {value, detail: 'Explicitly excluded.'};
>   return {value: 'invalid', detail: 'ALLOW_STACK_WORKFLOW_PRUNE must be the literal string yes or no; preserved.'};
file: `src/prune.ts`
> if (await api.source(workflow.path, top.head.sha) !== trustedSource) {
>     report.notes.push(`${workflow.name}: top workflow differs from trusted policy revision; preserved.`); return;
>   }

### 6. finding: a decision made on the triggering event snapshot goes stale: the stack existed two seconds before the job started, yet the run still saw `stack: null` and the lower-PR job ran
file: `docs/stack-tests.md`
> **Proven result:** the stack existed two seconds before either job started, but the run still retained the original opening-event data. Waiting for runner startup did not refresh that data or prevent the lower-PR job from starting in this test. This limitation is observed, not only inferred from CLI request order.
file: `docs/stack-tests.md`
> `github.event` contains the information attached to the event that created the run. It does not refresh when the job starts. Therefore the original `if:` condition cannot discover stack membership added after that event.
limits: single live run (attempt 1 of one opening run) on November 6, 2026, with `gh stack` v0.1.0; GitHub Actions-specific.
