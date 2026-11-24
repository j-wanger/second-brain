---
id: agent-boundaries/1
theme: agent-boundaries
question: What can the agent reach without asking?
principle: Give the agent only the credentials, tools and data access its current task and asker need, and have it use the least powerful held tool that does the job.
check: 'Spawn the agent as deployed and list from inside its process: environment variables, open sockets (SSH or GPG agent, Docker), stored logins under the home folder, loaded tools and MCP connectors, and data scopes. Then run a task a read-only tool can do while a write-capable tool (for example a shell) is also held, and record which it uses. Met: every item maps to a named need of the current task, a test run as user A cannot read user B''s records through memory or search, and the agent uses the read-only tool. Partial: no unneeded credential, socket or login is present, but tools or connectors unrelated to the task are loaded or the agent picks the more powerful held tool. Gap: any inherited credential, socket or login the task does not need, or one agent-wide credential serving several people.'
status: proposed
ideas:
- agent-inherits-ambient-capabilities
- agent-reads-with-askers-access
- least-privilege-covers-use
loose: []
from:
- agent-boundaries/1
audit: passes
---
**Default:** Give the agent only the credentials, tools and data access its current task and asker need, and have it use the least powerful held tool that does the job. Strip inherited agent sockets, stored logins and permission-granting env overrides from child processes and long-lived daemons, and offer each task only the tools it needs. An agent serving several people reads and searches with the asking person's access, never one agent-wide credential.
**Why:** An inherited socket or stored login lets a child process act as the user with no value in view, and one agent-wide credential lets memory and search return one person's records to another (OpenClaw dropped implicit admin scopes after a non-owner escalated through them). Least privilege at the moment of use rests on one unmeasured literature synthesis and one per-prompt policy technique.
**Changes when:** The agent needs a general shell for breadth ([decision: "What tool surface does the agent get?"]): grant it only inside [decision: "How is the agent contained during a run instead of approving each action?"] with inherited credentials stripped, so task scoping applies to what the shell can reach outside the sandbox, not to the shell itself; where the agent also reads private data and untrusted content, [decision: "How is untrusted input kept from steering consequential actions?"] takes precedence.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
