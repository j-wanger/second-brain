---
name: A tool's interface is context for the agent, tuned by evaluation
aliases: [tool design for agents, agent-computer interface, tools are prompts]
kind: process
parent: null
io: {input: "a prototype tool set and realistic multi-step tasks with verifiable outcomes", operation: "run agents, read transcripts and tool metrics, revise names, descriptions, parameters, outputs and errors, check on held-out tasks", output: "tools the agent calls correctly and cheaply"}
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
  - {hub: context-budget, role: also}
relations:
  - {to: represent-prompt-data-for-the-model, type: overlaps, why: "shared: text the model reads is shaped for the model; differs: this one covers a tool's interface and how to tune it, that one any data or schema placed in the prompt"}
  - {to: tool-output-states-its-limits, type: overlaps, why: "shared: tool output text is read as context and steers the agent; differs: that one covers disclosing limits, this one the whole interface and how to tune it"}
  - {to: agent-writes-programs-over-tools, type: overlaps, why: "shared: how tools are offered shapes how the agent uses them; differs: that one changes the unit of action from one call to a program over calls"}
  - {to: holdout-matches-the-claim, type: borrows_from, why: "tool revisions are checked on held-out tasks so the tools do not overfit the tuning set"}
---
A tool's name, description, parameters, output and error text are context the agent reads, not an API for programmers. Design them for the agent and tune them by running agents on realistic held-out tasks and reading transcripts.

## Implementations
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: tools are prototyped, evaluated on multi-step tasks, refactored by an agent from pasted transcripts and checked on a held-out set; prefix-versus-suffix namespacing is left to test per model
- notes/items/arxiv-org-abs-2405-15793.md: SWE-agent treats the model as a new kind of user: windowed file viewer, summarised search, lint-guarded edits, explicit empty-output messages
- notes/items/gh-oraios-serena.md: Serena addresses code by symbol name path (Class/method) backed by language servers, so addresses stay stable across chained edits, instead of line numbers and grep (unmeasured)
- notes/items/gh-oraios-serena.md: its Claude Code context marks built-in Read and Edit FORBIDDEN for code so the new tools get used; a tool can score zero because the agent ignores it, so log use (unmeasured)
- notes/items/gh-fallow-rs-fallow.md: a static analyzer built for agent callers emits typed JSON, stable finding fingerprints and documented exit codes (unmeasured)
- notes/items/gh-kucherenko-jscpd.md: a reporter for agents prints one line per clone with path-prefix compression; the docs claim about 79% fewer tokens than the console reporter (vendor claim, unverified)
- notes/items/gh-microsoft-playwright-mcp.md: pages as a text tree with element refs, not pixels (unmeasured)
- notes/items/gh-swe-agent-swe-agent.md: failures traced to a human-built interface; one config file holds all context
- notes/items/gh-apple-container.md: a tool-specific skill for coding agents holds a short command map plus 'never infer a subcommand from Docker, run --help' (unmeasured)
- notes/items/sourcegraph-com-blog-why-coding-agents-fail-large-codebases.md: tool capability and adoption are separate; count calls per session and check whether a call changed a decision, since an offered tool may never be used (unmeasured)
- notes/items/gh-badlogic-pi-skills.md: pi-skills scripts print plain key: value text and short failure lines that name the next command to run (unmeasured)
- notes/items/arxiv-org-abs-2602-18914.md: an agent picks a tool from its name, description and schema alone, never the code, so description quality is a measurable cause of wrong or missed selection
- notes/items/docs-claude-com-en-docs-agents-and-tools-tool-use-memory-tool.md: the model's built-in description says create overwrites while the reference handler errors on an existing file; the docs call both valid, so results can vary with the model's guess unless one behaviour is pinned (inferred, unmeasured)
- sources/repos/PramodBasavarajMenasi__siftwise.md: tool schemas are kept plain, every parameter described and no anyOf with null, because some clients' schema converters mishandle them (unmeasured)
Implementations
- notes/items/arxiv-org-abs-2606-15376.md: the authors attribute a tool-table gain to the list acting as a checklist, a tool's name (list_service_ports) suggesting a check the agent would not otherwise make (unmeasured attribution)
- notes/items/gh-chromedevtools-chrome-devtools-mcp.md: Chrome DevTools MCP's design principles: token-optimized summaries instead of raw JSON, small composable tools, actionable errors, and file paths for heavy assets (unmeasured)
- notes/items/arxiv-org-abs-2602-20426.md: Trace-Free+ targets descriptions written for humans (vague scope, unstated parameter formats, unnamed upstream dependencies), whose failures grow as more similar tools sit in context
- notes/items/gh-vercel-labs-agent-browser.md: its evals run agents to check they load the right skill and form valid commands, with an optional 1-5 model judge; a check on tool use, not task outcome (unmeasured)
- sources/repos/Aider-AI__aider.md: aider's edit-format principles: familiar from training data, simple with no escaping, line numbers or counts, high-level whole blocks, and parsed as flexibly as possible (unmeasured as a set)
- sources/repos/ChromeDevTools__chrome-devtools-mcp.md: design principles: return semantic summaries (LCP was 3.2s, not 50k lines of JSON) and a file path or URI for heavy assets, never the raw stream (unmeasured)
- sources/repos/ChromeDevTools__chrome-devtools-mcp.md: AGENTS.md checklist: a description states exact behaviour, an error path still returns the partial results the agent needs, and an identifier is issued only if a tool can resolve it later (unmeasured)
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: a send tool keeps a broadcast flag only for schema compatibility and rejects it with an error telling the agent to address recipients explicitly (unmeasured)
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: tool descriptions read as manuals with semantics, parameters, edge cases, a Do/Don't list, examples, and where to discover valid values such as agent names (unmeasured)
- sources/repos/Fission-AI__OpenSpec.md: in JSON mode the CLI prints exactly one JSON document on stdout, prose goes to stderr, and every problem comes in one envelope with a stable code and a one-sentence fix (unmeasured)
- sources/repos/Fission-AI__OpenSpec.md: the project's agent guide holds that good human UX is usually good agent UX: clear intent, discoverable state, unambiguous next actions and structured output (unmeasured)
- sources/repos/MykytaStel__repopilot.md: RepoPilot's MCP initialize instructions route each question to a tool and call findings evidence, not verdicts; its context tool drops the human task preamble since calling agents bring their own (unmeasured)
- sources/repos/PramodBasavarajMenasi__siftwise.md: the server instructions and tool descriptions say when in the workflow to call each tool, such as before running tests or before trying to fix (unmeasured)
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: the rewriting prompt asks each description to state purpose, when to use the tool and when not, what each parameter does, and what the tool does not return, prioritising prose over examples (unmeasured)
- sources/repos/SWE-agent__SWE-agent.md: docs/background/aci.md: good agent-computer interface design, like prompt engineering, leads to much better results; the measurement is the paper's (unmeasured here)
- sources/repos/SakanaAI__ShinkaEvolve.md: an inspect skill writes the top-k correct programs into one Markdown bundle, feedback and code truncated per program, instead of the agent browsing the run database (unmeasured)
- sources/repos/SprocketLab__librarydesignbench.md: a library an agent designed is scored by how fresh implementor agents build with it, against a no-library floor and a production-library comparator, same implementor and problems (unmeasured in the repo)
- sources/repos/UKGovernmentBEIS__inspect_ai.md: Inspect designs its eval control CLI for an LLM agent operator and puts discovery in launch output, help text and JSON errors, since an agent never reads the skill (design doc, unmeasured)
- sources/repos/YawLabs__ctxlint.md: ctxlint's tool server instructions hold only routing guidance (which tool covers which file class, which one writes, which is the cheap probe), leaving per-tool detail to each tool's description (unmeasured)
- sources/repos/ZiChuanLan__pi-purge.md: tool schemas travel in the API tools parameter, not the system prompt, so a prompt replaced down to a persona and working directory keeps tools working (unmeasured)
- sources/repos/aaif-goose__goose.md: model-caused errors (unknown tool, bad parameters, failing tool) return to the model as tool results written as recovery instructions, instead of ending the loop (unmeasured)
- sources/repos/agentskills__agentskills.md: the client guide says to omit an empty skill catalog and never register a skill tool with no valid options, since it confuses the model; the reference library still emits an empty block (the case to avoid, unmeasured)
- sources/repos/agentskills__agentskills.md: scripts for agents never prompt interactively, put data on stdout and diagnostics on stderr, are idempotent for retries, and bound output by default since harnesses truncate beyond 10-30K characters (unmeasured)
- sources/repos/anthropics__claude-plugins-official.md: MCP guidance treats tool schemas and descriptions as prompt engineering: say what a tool does not do, name the sibling tool, constrain parameters, and make errors name the next step (unmeasured)
- sources/repos/anthropics__skills.md: mcp-builder evaluates a server with 10 read-only, independent questions with stable answers, each needing many tool calls (unmeasured)
- sources/repos/anthropics__skills.md: MCP tool names carry a service prefix against collisions with other servers, and errors are reported inside the result with a suggested next step (unmeasured)
- sources/repos/badlogic__pi-skills.md: each tool is a small CLI script with a SKILL.md whose short description is written for the agent, not a resident tool server; the same folder works in several harnesses (unmeasured)
- sources/repos/anthropics__skills.md: prompt-audit.md: the most common tool-description failure is under-description; write a man-page contract (what, when, when not, parameters, caveats) and move steering and worked examples to skills (unmeasured)
- sources/repos/codescene-oss__codescene-mcp-server.md: the contributor guide calls tool descriptions runtime instructions for agents, not passive docs, and asks for complete but compact ones (unmeasured)
- sources/repos/commit-0__commit0.md: the prompt tells the model its edits apply by search/replace and that changing stub whitespace scores 0, making the model carry the edit tool's exact-match demand (unmeasured)
- sources/repos/dagger__container-use.md: tool results tell the agent to warn the user that uncommitted host changes are excluded, not to switch environments without permission, and that background processes ignore later file changes (unmeasured)
- sources/repos/dagger__container-use.md: in single-session mode tools drop the environment-id argument, and a second create fails with an error naming the open and allow_replace options (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post; no idea covered tool design as context tuned by evaluation; hub proposal agent-misuses-its-tools
- 2026-11-16 b49: refined with SWE-agent; aci-beat-shell-only and three ablation findings attached; statement unchanged
- 2026-11-16 b52: evidence attached from the cost-inefficient behaviours paper; statement unchanged
- 2026-11-16 b52: excess-code-blamed-library, fresh-consumer-tests-library and fresh-consumer-design-small-gain attached from LibraryDesignBench; statement unchanged
- 2026-11-16 b53: refined with Serena; statement unchanged
- 2026-11-16 b53: refined with Serena; statement unchanged
- 2026-11-16 b54: tools-say-no-change-made (technique) attached from Live-SWE-agent; statement unchanged
- 2026-11-16 b54: cite-new-file-lines-only (technique) attached from PR-Agent; statement unchanged
- 2026-11-16 f-b49: primary hub moved to agent-misuses-its-tools (accepted f-b49, verifier b49); old primary context-budget kept as also (wasted-model-calls also dropped: one also allowed)
- 2026-11-16 b57: refined with fallow; statement unchanged
- 2026-11-16 b57: refined with jscpd; statement unchanged
- 2026-11-16 b60: refined with Playwright MCP; action-reply-echoes-code and fixed-section-tool-replies attached; statement unchanged
- 2026-11-16 b60: refined with the SWE-agent repo study; statement unchanged
- 2026-11-16 b63: refined with apple/container; statement unchanged
- 2026-11-16 b63: all-caps-tool-push-death-spiral (evidence+) attached and refined with Sourcegraph's large-codebase post; statement unchanged
- 2026-11-17 b71: refined with pi-skills; statement unchanged
- 2026-11-17 b73: refined with the MCP description-smells paper; statement unchanged
- 2026-11-17 b74: refined with the Claude memory tool docs; statement unchanged
- 2026-11-17 b74: normalize-agent-input-quirks (technique) attached from tk (wedow/ticket); statement unchanged
- 2026-11-17 b74: terminal-only-tools-cost-by-model and string-replace-beat-diff-edits attached from Lita; statement unchanged
- 2026-11-17 b75: refined with CoAgent; statement unchanged
- 2026-11-17 b75: evidence attached from the SERA paper; statement unchanged
- 2026-11-17 b79: refined with chrome-devtools-mcp; address-elements-by-snapshot-uid and events-bucketed-per-navigation (technique) attached; statement unchanged
- 2026-11-17 b80: refined with Trace-Free+; statement unchanged
- 2026-11-17 b81: richer-tool-metadata-under-a-point (evidence-) attached from the enterprise tool-routing paper; statement unchanged, since it claims tuning by evaluation, not that richer text helps
- 2026-11-17 b81: refined with vercel-labs/agent-browser; ref-tagged-compact-tree and action-returns-snapshot-diff (technique) attached; statement unchanged
- 2026-11-17 b87: refined with the aider repo note; statement unchanged
- 2026-11-17 b90: refined with the BAML repo; overlaps relation to represent-prompt-data-for-the-model added; statement unchanged
- 2026-11-17 b90: refined with the chrome-devtools-mcp repo (design principles); statement unchanged
- 2026-11-17 b90: refined with the chrome-devtools-mcp repo (review checklist); statement unchanged
- 2026-11-17 b92: refined twice with the mcp_agent_mail_rust repo study; statement unchanged
- 2026-11-17 b92: second line from the same study (tool descriptions as manuals)
- 2026-11-17 b93: refined, Implementations line from the OpenSpec repo study
- 2026-11-17 b93: refined, Implementations line from the OpenSpec repo study
- 2026-11-17 f-b90: verifier b90 (log 13358): BAML combinators line moved to the new idea agent-writes-programs-over-tools; statement unchanged
- 2026-11-17 b99: refined with the RepoPilot repo study; statement unchanged
- 2026-11-17 b102: refined with the siftwise repo study; statement unchanged
- 2026-11-17 b103: refined with the tool-description replication package; statement unchanged
- 2026-11-17 b104: refined with the SWE-agent repo study; statement unchanged
- 2026-11-17 b105: refined with the ShinkaEvolve repo study; statement unchanged
- 2026-11-17 b105: refined with the LibraryDesignBench repo study; statement unchanged
- 2026-11-17 f-b102: warm-language-server-inline-hits (technique) and language-server-warmup-cut-turns (evidence+) attached (verifier b102, log 14687); statement unchanged
- 2026-11-17 f-b102: refined with the siftwise repo study, moved from guard-survives-runtime-change (verifier b102, log 14693); statement unchanged
- 2026-11-17 b107: Implementations line from the Inspect repo; statement unchanged
- 2026-11-17 b108: Implementations line from the ctxlint repo study
- 2026-11-17 b109: refined with the pi-purge repo study; statement unchanged
- 2026-11-17 b109: refined with the goose repo study; statement unchanged
- 2026-11-17 b111: refined with the Agent Skills repo study; statement unchanged
- 2026-11-17 b111: second Agent Skills line (script design for agent callers); statement unchanged
- 2026-11-17 b113: refined with the official Claude Code plugins repository; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b115: refined with the pi-skills repo study; statement unchanged
- 2026-11-17 f-b114: anthropics/skills man-page contract line moved here from five-pattern-tool-descriptions (verifier b114, log 16074); statement unchanged
- 2026-11-17 b119: refined with the codescene-mcp-server repo study; statement unchanged
- 2026-11-17 b120: refined with the Commit0 repo study; statement unchanged
- 2026-11-17 b120: text-tool-calls-for-non-native-models (technique) attached from the Continue repo study; statement unchanged
- 2026-11-17 b120: read-only-wording-disabled-channel (evidence+) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 b121: two Implementations lines from the container-use repo study; statement unchanged
- 2026-11-17 b121: (second line) single-session environment and its error text
- 2026-11-17 b125: runnable-next-steps-in-output and surfaces-return-same-findings (technique) attached from the fallow repo study; statement unchanged
