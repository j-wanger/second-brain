# Harness engineering/2: faithful rewordings of its governing ideas (drafts for review, 2026-11-26)
Source: sources/owner/2026-11-26-walkthrough-harness-engineering-2-model-output-contracts.md (owner answer "yes"), which replaced the mandatory tool-call format, the whole-prompt snapshot, the real-response recording for every reader and the fixed retry count. These drafts only implement that answer; the wording follows the reviewer's alignment. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Each statement is kept under the 40-word cap.

## answers-code-reads-go-through-typed-tools (signed; required)
- Current signed record: consumption/agreed.json, agreed 2026-11-18T14:49:53.770Z; also in every Atlas pull snapshot.
- Current statement: "When code consumes an agent's short answer (a verdict, a question with options), take it through a tool call with typed fields instead of parsing a text format. Text formats drift: extra sentences, dropped options, abandoned structure."
- Draft wording (35 words): "Use an explicit validated contract for model answers software acts on: suitable typed fields, structured output or constrained text. Check meaning, target and authority; neither valid formatting nor a keyword in prose establishes approval or completion."
- Display name: "Answers that drive software get a validated contract" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## assert-the-whole-assembled-prompt (no direct record, not yet covered by any agreed bundle; required)
- Current statement: "Test prompt assembly by asserting the whole assembled system and user prompt, not substrings, so any change to its structure, formatting or content fails a test instead of passing unseen."
- Draft wording (36 words): "Test prompt assembly for the content and structure that matter (instructions, task data, roles, escaping, conditional sections, tool definitions) by full snapshot, targeted assertions or stable projections, and check the request actually assembled at the boundary."
- Display name: "Test the parts of the assembled prompt that matter" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## test-model-output-readers-with-real-shapes (no direct record, not yet covered by any agreed bundle; optional clarification)
- Current statement: "Code that consumes model output is a large, weakly tested share of agent harnesses, and many of its branches only check presence or shape. Fake responses in its tests should keep real response shapes at the real binding."
- Draft wording (36 words): "Test model-output readers and the paths that use their results with fixtures faithful to the actual interface, recorded or constructed. Check important resulting actions and state, and keep assumptions in fakes distinct from observed behaviour."
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## dry-run-without-the-model (no direct record, not yet covered by any agreed bundle; optional clarification)
- Current statement: "Give an agent workflow a dry-run mode that skips the model step and emits synthetic structured output, so the paths around it (validation, artifacts, publishing) can be exercised and debugged without model spend."
- Draft wording (29 words): "Use model-free tests or safe dry runs with contract-faithful synthetic outputs to check surrounding software without unintended external actions. Their success does not establish model judgment or live-integration behaviour."
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## Why the two clarifications are optional
- test-model-output-readers-with-real-shapes already allows constructed fixtures if "real response shapes" is read as faithful to the interface; the draft removes the reading that every fake must be a recorded real response.
- dry-run-without-the-model is compatible; the draft drops the reading that every workflow needs a dedicated dry-run mode (existing adequate mechanisms may serve, with no new mode or extra model call required) and adds what a model-free check does not prove. Either may be left unchanged at the closeout if the reviewer prefers.
