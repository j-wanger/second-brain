# Harness engineering/5: faithful rewordings of its governing ideas (drafts for review, 2026-11-26)
Source: sources/owner/2026-11-26-walkthrough-harness-engineering-5-tool-choices.md (owner answer "Agreed"), which replaced the blanket requirements for separate structured tools, no overlapping tools, measured benefit before any scripting, and processes stored only as editable files. These drafts only implement that answer (the extension-placement wording follows the reviewer's qualifier): two signed replacements and four unsigned ones. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Each statement is kept under the 40-word cap.

## consolidate-tools-by-task (signed; narrow conflict: "a few tools" reads as a count goal)
- Current signed record: consumption/agreed.json, agreed 2026-11-18T16:06:34.568Z; also in every Atlas pull snapshot.
- Current statement: "Applied to the tool set: offer a few tools, each matching a task the agent does, rather than one per API endpoint. Overlapping tools can distract the agent."
- Draft wording (36 words): "Offer clear, task-shaped tools with the least powerful suitable capability, removing confusing duplicates where that helps but keeping alternatives that serve different needs; neither a fixed small count nor one tool per endpoint is the goal."
- Display name: "Offer clear, task-shaped tools, not one per endpoint" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## agent-writes-programs-over-tools (signed; conflict: a program each turn, without the barriers)
- Current signed record: consumption/agreed.json, agreed 2026-11-18T16:09:12.079Z; also in every Atlas pull snapshot.
- Current statement: "Let an agent write and run a small program over its tools each turn, sequencing, looping and combining calls, instead of one tool call per model turn, so the model is not in every iteration of a loop."
- Draft wording (37 words): "Let an agent combine tool calls in a small program or batch when that improves the work, respecting dependencies and required inspection or authorization, keeping limits and stops effective, and preserving each call's failure or unknown outcome."
- Display name: "Let the agent script its tool calls when it helps" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## promote-actions-the-harness-must-see (no direct record, not yet covered by any agreed bundle; conflict: makes a typed tool the way to gate an action)
- Current statement: "A shell tool gives an agent breadth but gives the harness only an opaque command string. Start with it; promote an action to a typed tool when the harness must gate, render, audit or parallelize it."
- Draft wording (36 words): "A shell gives breadth but an opaque command string. Check and control consequential actions and their actual targets outside the model through every route; a typed tool is one way, a properly controlled command line another."
- Display name: "Control consequential actions through every route" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## write-tools-during-the-task (no direct record, not yet covered by any agreed bundle; conflict: mandates a tool-writing prompt and per-result reminder)
- Current statement: "Instead of searching offline for a better harness, prompt the agent to write small task-specific tools while it works, reminding it after each tool result. Whether this helps depends on the model: weak models can loop on tool-making."
- Draft wording (37 words): "An agent may write small task-specific helpers and tests inside the approved workspace when useful; check they work and weigh their benefit against existing tools. Weak models can loop on tool-making; no prompt or reminder is required."
- Display name: "Let an agent write task helpers when they help" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## keep-agent-operated-processes-as-code (no direct record, not yet covered by any agreed bundle; conflict: only editable files; GUI or wiki called unusable)
- Current statement: "Keep every process an agent should operate as files it can read and change, such as CI config, rules, release scripts and templates. A process held in a GUI, a wiki or someone's head is one the agent cannot operate."
- Draft wording (36 words): "Make a process an agent should operate accessible and understandable through a suitable interface: files and code often help, and a supported application or wiki can serve. Reading a process grants no permission to change it."
- Display name: "Make processes an agent operates accessible to it" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## extension-placement-sets-its-reach (no direct record, not yet covered by any agreed bundle; narrow: an absolute claim about tool servers, and no admission or provenance)
- Current statement: "An extension placed between the client and the agent can change what the agent sees: its context, its tools and the responses it gets. A tool server behind the agent can only answer the calls the agent makes."
- Draft wording (35 words): "An extension between client and agent can change what the agent sees: its context, tools and results. Admit it under the same authority checks, and preserve the relevant source, status and failure information it handles."
- Display name: "An extension that changes what the agent sees needs admission" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## tool-exposure-timing (signed 2026-11-18T16:09:28.238Z; compatible, unchanged)
- Current statement: "Applied to tools: the same tool given from the first step can hurt, while given after an event, such as repeated failed attempts, it can help."
- A can-help claim about timing, with repeated failures as one example event, not a universal trigger; compatible, so it stays unchanged.

## Closeout queue
- The reviewer accepted all six drafts as faithful implementation (review/codex-review/harness-engineering-5-audit-2026-11-26.md); all six are queued for the theme closeout: consolidate-tools-by-task and agent-writes-programs-over-tools through owner-accepted rewording proposals (signed), and promote-actions-the-harness-must-see, write-tools-during-the-task, keep-agent-operated-processes-as-code and extension-placement-sets-its-reach through direct statement edits with History lines (unsigned), before final bundling. tool-exposure-timing stays unchanged. Nothing is applied now.
