---
repo: nolabs-ai__nono
url: https://github.com/nolabs-ai/nono
commit: 9297e2c31d3a4a2f0c23e4eb54322869d309edbb
studied: 2026-11-16
files_read: [README.md, AGENTS.md, NOGENT.md, ROADMAP.md, neps/0008-session-flight-recorder.md, crates/nono-proxy/src/token.rs, crates/nono-proxy/src/filter.rs, crates/nono-cli/src/approval_runtime.rs, crates/nono-cli/src/terminal_approval.rs, crates/nono-cli/src/instruction_deny.rs, crates/nono-cli/src/tool-sandbox/mod.rs, crates/nono-cli/src/tool-sandbox/shim.rs, crates/nono/src/undo/merkle.rs]
---
A Rust runtime-security tool that wraps any coding agent in a kernel-enforced sandbox (Landlock, Seatbelt), with a supervisor-side proxy for network filtering and credential injection, per-command tool sandboxes, signed instruction files, audit and rollback.

## Items

### 1. technique: The agent never holds real credentials: its env var holds a phantom token, and the out-of-sandbox proxy swaps in the real secret just before forwarding upstream.
file: `crates/nono-proxy/src/token.rs`
> //! Each proxy session gets a unique cryptographic token used to authenticate
> //! requests to the proxy. For reverse proxy credential routes the token is
> //! delivered transparently — nono sets the credential env var (e.g.
> //! `GITHUB_TOKEN`) to the phantom token inside the sandbox, so standard API
> //! clients include it automatically in the service-specific auth header. For
> //! CONNECT tunnel requests the token is validated via `Proxy-Authorization`.
> //! This prevents other local processes from hijacking the proxy session.
file: `NOGENT.md`
> - Phantom tokens must not be accepted as real credentials upstream. They are
>   markers used to prove the child is using the managed proxy path.

### 2. technique: Human-approval prompts fail closed: with no terminal the request is denied, and an unanswered prompt times out after 600 seconds as a non-grant.
file: `crates/nono-cli/src/terminal_approval.rs`
> pub(crate) const TERMINAL_APPROVAL_TIMEOUT: Duration = Duration::from_secs(600);
file: `crates/nono-cli/src/terminal_approval.rs`
> /// Prints capability expansion requests to stderr and reads the user's
> /// response from `/dev/tty` (not stdin, which belongs to the sandboxed child).
> ///
> /// Returns `Denied` automatically if no terminal is available.
file: `NOGENT.md`
> - Approval defaults and backend routing must deny on timeout, backend failure,
>   malformed request, and missing backend.

### 3. technique: Instruction and skill files that pass Sigstore verification before launch get per-file kernel write-deny rules, so the agent cannot rewrite its own instructions even inside a writable directory.
file: `crates/nono-cli/src/instruction_deny.rs`
> //! After the pre-exec trust scan verifies files, this module injects
> //! literal `(deny file-write-data ...)` rules into the Seatbelt profile
> //! for each verified file. This makes verified files structurally immutable
> //! at the kernel level — the agent cannot tamper with them even though the
> //! parent directory has write access granted.

### 4. technique: Filesystem snapshots are committed to a Merkle root over path-bound file hashes, giving a tamper-evident record of what an agent did or did not modify, alongside restore.
file: `crates/nono/src/undo/merkle.rs`
> //! Computes a Merkle root that cryptographically commits to the entire
> //! filesystem state captured by a snapshot. The root is a single 32-byte
> //! value - any change to any file path or content changes the root.
> //!
> //! This root is the value that will be signed by a hardware key to provide
> //! tamper-evident proof of what an AI agent did or didn't modify.

### 5. technique: Agent network egress goes through a proxy that checks the host allowlist before DNS, then checks resolved IPs against a non-overridable link-local deny floor against cloud-metadata SSRF.
file: `crates/nono-proxy/src/filter.rs`
> //! Checks the hostname against the allowlist/deny list before resolving DNS,
> //! then resolves and checks the resulting IPs against the link-local range
> //! (cloud metadata SSRF protection).
file: `NOGENT.md`
> - Cloud metadata hosts and link-local IPs are a non-overridable deny floor.
> - DNS must be resolved once, checked, and then the checked socket addresses
>   must be used for the connection to avoid DNS rebinding.

### 6. technique: Commands the agent runs are mediated through shim copies of the binary that call a session broker, which authenticates the caller and authorizes each command under its own policy and credentials.
file: `crates/nono-cli/src/tool-sandbox/shim.rs`
> //! Session-local broker discovery for copies of the nono executable.
> //!
> //! These paths only select a broker. The broker must still authenticate the
> //! shim, its peer process and session ancestry, and authorize the command.
file: `README.md`
> - The `aws` CLI can use a credential, but `curl` can’t.
> - `gh` can read issues and PRs, but can only post to `org/foo`.
> - `git` can call `ssh` under its own policy, while the agent cannot call `ssh` directly.

### 7. instance: Agent sandbox reviewed under a hostile-child threat model: assume the agent is malicious, treat agent-generated files and config as untrusted, prefer a clear deny over a surprising allow (unmeasured).
file: `NOGENT.md`
> - Start from the assumption that the sandboxed child is malicious.
> - Treat profiles, packages, registry responses, environment variables, paths,
>   command arguments, URLs, headers, and agent-generated files as untrusted input.
> - Prefer a clear deny over a surprising allow. Compatibility cannot silently
>   downgrade enforcement.

### 8. instance: Proposed agent audit log records which enforcement sources were live, so an empty log can be told apart from a blind one (draft design, unmeasured).
file: `neps/0008-session-flight-recorder.md`
> Make the audit log a complete, self-describing record of an agent session:
> every access nono denied, from every enforcement layer, with the reason and
> the process responsible; every grant the agent held; every allowed access to
> paths an operator marked as sensitive; and a statement of which sources were
> live, so an operator can tell "nothing happened" apart from "nono could not
> see it".
