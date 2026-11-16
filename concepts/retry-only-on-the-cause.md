---
name: Retry on the failure's cause, and only if the world has not moved
aliases: [retry classification, superseded-run guard, self-inflicted retry loop]
kind: principle
parent: null
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: bind-check-to-hash, type: borrows_from, why: "a failure belongs to the state it was about; a retry after that state moved acts on a void result"}
  - {to: limits-outside-the-agent, type: bounds, why: "a retry budget caps a loop that causes its own failures but does not fix it"}
---
An automatic retry classifies the failure from the evidence, not a status word, and check that the world has not moved before retrying. Otherwise retries can cause the failures they answer, and a bigger budget only lengthens the loop.

## Implementations
- notes/items/docs-github-com-en-actions-writing-workflows-choosing-what-your-workflow-does-co.md: a CI waiter called any cancelled run with no failed jobs a capacity cancel and re-ran it; reruns of superseded runs cancelled newer runs in the same concurrency group (the case to avoid)
- bound: notes/items/mill-build-org-blog-4-flaky-tests-html.md: a retry that repeats the same conditions, such as the same shard at the same parallelism, can fail twice from a contention flake, so failing twice is not proof of a real break (unmeasured)
- bound: notes/items/go-dev-wiki-watchflakes.md: one rerun can hide a real intermittent break; a race failing half the time passes its rerun half the time (inferred arithmetic, unmeasured)

## History
- 2026-11-16 b7: created from the GitHub Actions concurrency docs and incident analysis; status-word-hides-cause, self-inflicted-retry-failures and superseded-tip-guard attached
- 2026-11-16 b7: bounded with Li Haoyi's flaky tests post; statement unchanged; retry-known-flakes-on-clean-machine attached
- 2026-11-16 b8: refined with Go's watchflakes; statement unchanged; bound on single reruns
