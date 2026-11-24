---
id: agent-boundaries/8
theme: agent-boundaries
question: Who may write the instructions, config and code an agent loads to steer itself?
principle: Let an agent load instructions, config, skills, hooks and tooling only in a version a person or outside check admitted; the agent never writes the copies it loads.
check: 'List every file the agent loads at session start or that runs on its behalf (instruction files, generated context files such as AGENTS.md, settings, hooks, skills, MCP config, .git/hooks, memory loaded at start) and every installed third-party extension, skill, plugin and tool server, including those run by unsandboxed helper tools; try to write each file from inside the agent and from any orchestrating agent. Met: every write to the fixed list, to generated loaded files and to executable state is denied by the harness or sandbox, generated loaded files are written only by a harness or CI job, loaded memory carries an origin tag, and every third-party item is pinned to an exact version or hash, installed with lifecycle scripts off, and has a review record covering its body and bundled files. Partial: some files are caught only at merge, by lint or by review after the write, or third-party items are pinned but some lack a full-content review. Noted, not scored: a publish-date cutoff (protection inferred from one incident). Gap: the agent
  can write a file the next session loads as instruction or runs as code, or any third-party item floats to latest, runs install scripts, or was admitted on its description or badge alone.'
status: proposed
ideas:
- agent-writable-state-is-attack-surface
- govern-agent-config-like-ci
- pin-installed-agent-tooling
- vet-skill-by-full-content
loose: []
from:
- agent-boundaries/9
- agent-boundaries/10
audit: passes
---
**Default:** Let an agent load instructions, config, skills, hooks and tooling only in a version a person or outside check admitted; the agent never writes the copies it loads. The harness blocks agent writes to a fixed list of its instruction, config, hook and skill files and to state that runs as code, git hooks included, at the write rather than at merge. Facts generated from the record into a file the agent loads as instructions (such as AGENTS.md) are written by a harness or CI job outside the agent's write access; this takes precedence over [decision: "Which candidate entries are worth admitting to memory?"]. Other state the agent writes and later loads (memory notes, lessons, compaction or handoff summaries) keeps its origin's trust tier and passes [decision: "Which sources may write to memory, and how are entries from untrusted sources handled?"]; a lesson that would steer behaviour reaches a skill or instruction file only through a person or outside check, which takes precedence over memory admission. Third-party extensions, skills, plugins and tool servers are admitted pinned to an exact version with a publish-date cutoff and install scripts off (protection inferred from one incident), after review of the body, code examples, templates and bundled files; a vendor badge is not a signature.
**Why:** Persistent state an agent both loads and writes lets one poisoned write act in later sessions (self-written compaction summaries added permission rules the record lacked, with no attacker), and git hooks an agent writes are an escape path. Third-party tooling runs with the user's access on load, and a measured attack placed unauthorized operations in a skill's code example or template, which a description-only check never sees.
**Changes when:** The product is built to improve itself and the agent must change its own prompts or skills: write the changes outside the tree the agent runs in, as a proposal a person or outside check activates before the next session loads it; executable changes always need a person, and cutting instruction text follows [decision: "Who may delete or cut instruction text, and on what evidence?"]. For third-party tooling: none known yet.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-24: corrected after independent review: check: publish-date cutoff for third-party items noted, not scored, since its protection is inferred from one incident
