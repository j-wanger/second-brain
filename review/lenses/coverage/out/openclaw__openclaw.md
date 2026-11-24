---
repo: openclaw__openclaw
lens: coverage
---
## Items

### technique: OpenClaw steering never interrupts a running tool: after a sequential call finishes, a waiting steer skips the unstarted sequential tail, each skipped call gets a synthetic 'Skipped to process an incoming message.' result, and parallel batches are never skipped
file: `docs/concepts/queue-steering.md`
> 3. A running call finishes. If a steer is waiting afterward, the unstarted sequential tail is skipped.
> 4. In parallel mode, OpenClaw prepares and launches calls together without a steering checkpoint. Waiting steering never skips a parallel batch.
> 5. Every skipped call receives paired tool start/end events and a synthetic result (`Skipped to process an incoming message.`), in assistant source order. The result tells the model that the tool did not run, and the Control UI labels it **Skipped**.
decision: harness-engineering/9 (mechanism): Defines the 'safe point' for steering concretely: between tool calls, dropping the not-yet-started plan, with paired synthetic results so the transcript stays valid.

### instance: OpenClaw notes that steering another person's message into a running turn lets them act with the turn owner's permissions; with collaborative steering off and quiet fallback selected, that input queues as a separate turn under its sender's identity and policy (unmeasured)
file: `docs/concepts/queue-steering.md`
> `messages.queue.allowCollaborativeSteering` defaults to `true`. Operators can set it to `false` to keep participants’ executions separate. When Bob's admitted human input joins Alice's active turn in the same conversation, the execution keeps Alice's identity and prepared permissions. Bob can influence actions using permissions Alice has that Bob does not.
file: `docs/concepts/queue-steering.md`
> With the option set to `false` and quiet fallback selected, another person’s input queues for a separate execution under their identity and current policy.
decision: harness-engineering/9 (condition): Gives a condition under which steering should give way to queueing: when the sender is not the principal whose permissions the running turn holds.

### instance: OpenClaw returns a steer to the follow-up queue after its 120-second delivery deadline only if it proves the message was withdrawn unconsumed; otherwise it is not replayed. A steer waiting when the model request fails runs later as its own turn (unmeasured)
file: `docs/concepts/queue-steering.md`
> If the built-in runtime reaches its 120-second transcript-delivery deadline and proves that it removed the exact queued message before submission, that input returns to followup custody in its original queue position. Younger steers already accepted by the active run stay there and are not replayed. A timeout without proven withdrawal remains non-replayable because the runtime may still consume the input; this also applies to the native Codex confirmation timeout.
file: `docs/concepts/queue-steering.md`
> When a model request fails while a steered message is still waiting, that message does not take over the turn: OpenClaw retries or falls back for the original message, and the steered message runs as its own turn afterwards.
decision: harness-engineering/9 (condition): Refines 'never dropped when a steer fails': fall back to the queue only when the steer provably was not consumed, so the message is not delivered twice.
