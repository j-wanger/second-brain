---
repo: pydantic__pydantic-ai
lens: coverage
---
## Items

### technique: pydantic-ai Code Mode can speculatively start named side-effect-free tool calls while the model is still streaming the code, overlapping tool latency with generation; the docs warn read-only is not sufficient and say to compare total latency with speculation on and off
file: `docs/harness/code-mode.md`
> `speculate` starts side-effect-free tool calls while the model is still writing the
> `run_code` call. As the `code` argument streams in, `CodeMode` looks for calls to the named
> tools whose arguments are all keyword literals.
file: `docs/harness/code-mode.md`
> A speculated call can run for a branch the snippet never takes. Read-only is necessary but
> not sufficient: reading changing state earlier can produce a different answer.
file: `docs/harness/code-mode.md`
> `hidden_ms` is **not measured end-to-end time saved**: calls can overlap, and it includes time
> spent waiting for a launch that was still running when claimed, or for a parallel
> `InputGuardrail` verdict. Compare total run latency and external request cost with speculation
> on and off.
decision: harness-engineering/10 (condition): Starting work early is safe only for calls whose results stay acceptable if launched early or never used; otherwise early starts cost or mislead.

### instance: pydantic-ai's test guide says to snapshot a projection of the outbound request body (content_blocks, message_shape, cache_breakpoints), not the whole body, so the fields a claim rests on are pinned without churn from unrelated changes (unmeasured)
file: `tests/AGENTS.md`
> **An httpx request hook — the boundary tap, and the first reach.** Request the `request_capture` fixture from `tests/conftest.py`, route the provider through `request_capture.client`, and assert on `request_capture.body(path_suffix)`; see `test_anthropic_code_execution_tool_container_reuse` in `tests/models/test_anthropic.py`. For an Anthropic model the `anthropic_model` factory does the routing, so `anthropic_model('claude-sonnet-4-5', capture=True)` is the whole setup. The fixture's client is an `httpx2.AsyncClient` carrying an `event_hooks={'request': [...]}` recorder, and event hooks run inside `AsyncClient.send`, above cassetter's transport patches, so the hook fires on replay too and observes the request the live code actually built — a field the code stops sending fails the assertion instead of hiding behind a frozen recording. It costs the cassette nothing: matching is untouched, so fields that legitimately vary stay free to vary, and it sees what a cassette will not, headers included (the recording hooks in `tests/cassette_hooks.py` strip `anthropic-*`, so the wire is the only place a test can assert beta gating). Snapshot a projection of the body rather than the body itself — `content_blocks`, `message_shape` and `cache_breakpoints`, in `tests/models/conftest.py`, pin the fields a claim rests on without churning on unrelated conversation-shape changes. The fixture is reachable from anywhere under `tests/`; those three projections are not. A test outside `tests/models/` imports them explicitly (`from tests.models.conftest import message_shape`) rather than re-implementing the comprehension inline. The shared fixture works only when the provider accepts `httpx2.AsyncClient` as its injected client. Check the provider signature before using it. `GroqProvider` requires legacy `httpx.AsyncClient`, and `HuggingFaceProvider` rejects `http_client` in favor of `hf_client`; capture those SDK boundaries with provider-specific clients. A provider on another transport taps its own send-time event for the same reason — see `_capture_bedrock_request_headers` in `tests/models/test_bedrock.py`, a botocore `before-send` handler.
decision: harness-engineering/12 (condition): A stated case where a test pins a projection, not the whole payload: whole-body snapshots churn on unrelated shape changes.

### instance: pydantic-ai: a snapshot of the request a VCR cassette holds does not catch drift, because the frozen recording keeps passing after live code stops sending a field; a request hook at the send boundary does (unmeasured)
file: `tests/AGENTS.md`
> **Snapshot the request body — the review surface.** `single_request_body` in `tests/cassette_utils.py` decodes the request the *cassette* holds, so `assert single_request_body(vcr) == snapshot({...})` puts the whole outbound payload in the test body instead of leaving it buried in a long YAML. What it does not do is catch drift: the recording is frozen, so it keeps passing after the live code stops sending a field, and a recording can already disagree with what the code sends today. Its second job is at re-record time, where a changed payload surfaces as a snapshot diff. Where a hook is attached, snapshot what the hook captured instead — same review surface, and it is the request that is actually going out.
decision: harness-engineering/12 (condition): Recorded real shapes are not enough on their own: the assertion must sit at the binding the live code uses, or a replayed fixture hides drift.
