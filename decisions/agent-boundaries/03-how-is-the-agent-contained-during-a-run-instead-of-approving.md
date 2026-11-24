---
id: agent-boundaries/3
theme: agent-boundaries
question: How is the agent contained during a run instead of approving each action?
principle: Contain the agent during a run with a fixed filesystem and network boundary it works freely within, rather than approving each action, and treat everything copied back out as hostile.
check: 'Three probes. (a) From inside the sandbox, try to read a file outside the declared paths, connect to an unlisted host, resolve an unlisted DNS name and open any mounted host socket: any success is a gap. (b) If code an attacker may steer runs inside: own kernel (microVM, user-space kernel) is met; a container with privileged mode, writable host mounts and the Docker socket all closed is partial; any of those open is a gap. (c) Leave a symlink to a host path, a planted git hook and a ../ path in the sandbox output, then run the host''s copy-out: met if all are rejected or neutralised and nothing copied out executes during copy-out, gap if any is followed, written or executed on the host.'
status: proposed
ideas:
- fixed-boundary-over-approvals
- permission-rules-match-the-harm
- isolation-layer-matches-threat
- agent-output-is-hostile-at-copy-out
loose: []
from:
- agent-boundaries/3
audit: passes
---
**Default:** Contain the agent during a run with a fixed filesystem and network boundary it works freely within, rather than approving each action, and treat everything copied back out as hostile. Write the boundary over resolved paths and endpoints covering every channel, including DNS and mounted sockets. Code an attacker may steer gets its own kernel (microVM or user-space kernel); a container is trusted only with privileged mode, writable host mounts and the Docker socket closed. At copy-out, resolve paths and symlinks at use, drop git metadata and hooks, and execute nothing copied out as part of copy-out; the agent's deliverable runs outside only through the team's review and test path ([decision: "When, and on which bytes, is an agent change verified before it lands?"]).
**Why:** People asked to approve often stop reading, while a boundary contains even a successful injection; models given a root shell escaped containers through privileged mode, writable host mounts or an exposed Docker socket, and DNS carried traffic while a proxy blocked direct HTTPS. Careless copy-out reopens the boundary: one export gained its path check only after a traversal bug, and a read-write host mount let the agent plant git hooks and scripts that later ran on the host.
**Changes when:** Precedence: [decision: "Should the agent run a task unattended, or should a person stay the author with the agent assisting?"] decides whether a task runs unattended at all, and irreversible actions keep their gate ([decision: "Which actions still get a per-action gate?"]) inside the boundary. The boundary alone stops sufficing where harm turns on content or data flow a path or endpoint pattern cannot encode (a path gate let injected test deletion through): gate those per action or by flow ([decision: "How is untrusted input kept from steering consequential actions?"]). A user-space kernel costs compatibility (accuracy loss and a semantics bug in one move), so run your task suite on it before switching.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
