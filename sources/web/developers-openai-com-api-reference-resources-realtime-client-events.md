---
url: https://developers.openai.com/api/reference/resources/realtime/client-events
title: "Realtime API client events (turn_detection interrupt_response; conversation.item.truncate)"
publisher: "OpenAI"
published: "unknown"
fetched: 2026-11-24
source_type: docs
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Realtime API client events (turn_detection interrupt_response; conversation.item.truncate) (OpenAI, unknown).

## Items

### 1. technique: In the Realtime API, user speech can be set to cancel the in-flight response, and truncating unplayed audio deletes the server-side transcript so the context holds no text the user did not hear.
url: https://developers.openai.com/api/reference/resources/realtime/client-events
> Whether or not to automatically interrupt (cancel) any ongoing response with output to the default
> If `true` then the response will be cancelled, otherwise it will continue until complete.
> The server will produce audio faster than realtime, so this event is useful when the user interrupts
> Truncating audio will delete the server-side text transcript to ensure there
> is not text in the context that hasn't been heard by the user.
limits: API reference; unmeasured; voice conversation, not long tool-using agent turns.
decision: harness-engineering/9 (condition): A setting where new input aborts the running output instead of steering or queueing, and the context is rewritten to match what was delivered.
