---
name: Check an agent's configuration with code
aliases: [configuration health, config lint]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: check-a-setting-by-its-effect, type: overlaps, why: "shared: an agent's setup can be silently unwired; differs: this one catches malformed configuration by form, that one a well-formed setting with no effect"}
---
A malformed agent configuration, such as a misspelt hook event or key, or a hook pointing at a missing script, can leave part of the setup unwired while the agent runs on. Check the configuration itself with deterministic code.

## Implementations
- bound: notes/items/gh-antoga-agents-contract.md: a required-sections check is only a shape check; a file with plausible empty content passes, so it cannot show the instructions are true or useful (unmeasured)
- bound: sources/repos/anthropics__claude-code-action.md: the hardening check reads only jobs that run the action or name its federation rule, so it cannot see a job calling the model another way
- notes/items/learn-chatgpt-com-docs-agent-configuration-rules.md: in Codex's interactive app one bad rule example fails the parse and drops every user and project rule, deny rules included, leaving admin policy and a warning (the case to avoid; the note prefers the last valid policy)
- sources/repos/codeintegrity-ai__mutahunter.md: the system prompt tells the model to read a provided syntax tree, but the engine never passes one, so the model gets none (the case to avoid, unmeasured)
- notes/items/gh-redhat-community-ai-tools-harness-eval.md: a deterministic lint for nine assistants' agent configuration asks whether the shipped configuration works; one rule checks that each hook command's script exists (unmeasured)
- notes/items/gh-ast-grep-ast-grep.md: ast-grep's rule schema denies unknown fields, so a misspelt rule key fails loudly instead of silently matching nothing (unmeasured)
- notes/items/gh-openai-skills.md: harness metadata sits in a machine-read file out of the agent's text, and a deterministic validator checks the skill frontmatter keys and name format (unmeasured)
- notes/items/gh-dicklesworthstone-destructive-command-guard.md: dcg's changelog records several blocks that silently became no opinion because the reply used the wrong agent's hook format; pin each runtime's reply format with a test (count not given)
- +5 more like these: sources/repos/ControllableModel__SWE-Skills-Bench.md; sources/repos/Infini-AI-Lab__hermit.md; sources/repos/anthropics__claude-agent-sdk-python.md; sources/repos/jeduden__mdsmith.md; sources/repos/trailofbits__skills.md
- sources/repos/ControllableModel__SWE-Skills-Bench.md: an agent CLI given an unknown self-hosted model cannot trigger auto-compaction unless its context window is declared (unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: Hermit audits that every path and tool the context advertises exists (unmeasured)
- sources/repos/anthropics__claude-agent-sdk-python.md: a script fails the build when a workflow job that calls the agent lacks auto permission mode, the egress firewall or the bar on publishing credentials (unmeasured)
- sources/repos/jeduden__mdsmith.md: every skill file is linted as a document kind against a schema prototype (name pattern, non-empty description, typed front-matter keys) and capped at 600 lines (unmeasured)
- sources/repos/trailofbits__skills.md: the plugin validator rejects agent files declaring the wrong tool-restriction key, since the loader silently ignores it and the agent inherits every tool (unmeasured)

## History
- 2026-11-16 f-b47: created (verifier b47, log 6950): the b47 store_gap said no idea states it, which makes it new, not an attach to guard-the-boundary-out-of-reach; near-miss-config-key-check moved here; placed under agent-oversteps-its-limits as closest (an unwired guard leaves a limit unheld); no hub names broken configuration
- 2026-11-16 b56: refined with ast-grep; statement unchanged
- 2026-11-16 b60: refined with openai/skills; statement unchanged
- 2026-11-16 f-b56: ast-grep line removed (verifier b56, log 8659): a lint tool's rule schema is not agent configuration, and 'instead of silently matching nothing' is not in the source; statement unchanged
- 2026-11-17 b72: refined with dcg (Destructive Command Guard); statement unchanged
- 2026-11-17 b73: refined with the agents-contract repo study; statement unchanged; bound on what a config lint shows
- 2026-11-17 b78: disable-option-never-disabled (evidence-) attached from the agent_summary gist: a well-formed option with no effect passes a form check; statement unchanged, as it does not claim a form check catches every unwired setting
- 2026-11-17 b81: installed-skill-matches-bundled (technique) attached from microsoft/playwright-cli; statement unchanged
- 2026-11-17 f-b78: disable-option-never-disabled detached (verifier b78, log 11913: the evidence- limited nothing the statement claims); overlaps relation to check-a-setting-by-its-effect; statement unchanged
- 2026-11-17 b83: refined with the Codex rules docs; rule-carries-its-examples (technique) attached; statement unchanged
- 2026-11-17 b85: refined with the Codex hooks study; runtime-neutral-guard-core (technique) attached; statement unchanged
- 2026-11-17 m-b83: union-merge repair: lanes' lines restored to base-then-appended order and this round's own new line shortened to fit the cap; no source dropped; statement unchanged
- 2026-11-17 f-b85: runtime-neutral-guard-core dropped (verifier b85, log 12889): an architecture for porting guards, not a check of configuration; statement unchanged
- 2026-11-17 f-b85: Codex hooks line moved to check-a-setting-by-its-effect (verifier b85, log 12890): the skipped hook is well-formed, and proving it ran is a check by effect; statement unchanged
- 2026-11-17 f-m-b83: b83's Codex rules line gets back 'interactive app' and 'and a warning' (verifier m-b83, log 13075): without the scope it said Codex in general drops every user rule, which the source contradicts for headless codex exec
- 2026-11-17 b91: Implementations line from SWE-Skills-Bench
- 2026-11-17 b96: refined with the Hermit repo; statement unchanged
- 2026-11-17 b113: refined with the Claude Agent SDK repository; statement unchanged
- 2026-11-17 b113: bound line from the claude-code-action repository; statement unchanged
- 2026-11-17 b119: refined with the Mutahunter repo; statement unchanged
- 2026-11-17 b122: refined with the seatbelt repo note; statement unchanged
- 2026-11-17 f-b122: verifier b122 (log 16963): seatbelt line removed; a well-formed hook that never ran belongs on check-a-setting-by-its-effect, which is full; held for an owner ruling; statement unchanged
- 2026-11-17 b133: refined with the mdsmith repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenDev repo study; prompt-key-mismatch-hid-sections (finding) attached; statement unchanged
- 2026-11-18 f-b147: verifier b147 (log 19758): opendev-to__opendev line removed; a documented, well-formed setting that no runtime path consumes is check-a-setting-by-its-effect's case, not a malformed config; that file's counted body is full (an 8th counted line overruns 250 words), so the line is held for an owner ruling (precedent f-b122); statement unchanged
- 2026-11-18 b160: Implementations line from the trailofbits skills repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
