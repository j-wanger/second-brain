---
repo: smol-machines__smolvm
url: https://github.com/smol-machines/smolvm
commit: a383dd4a50b290f516c36ab6ec900a60e228d8a7
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/README.md, docs/credential-substitution.md, docs/mediated-egress.md, docs/branching.md, docs/coding-agent/SKILL.md, docs/throwaway-machine/SKILL.md, crates/smolvm-credentials/src/intercept.rs, crates/smolvm-network/src/tcp_relay.rs, bench/RESULTS.md, demo/BENCHMARKS.md, docs/security-model.md, docs/limitations.md, docs/usage-journal.md, crates/smolvm-agent/src/INTENT.md, examples/amp-orbs/README.md, docs/coding-agent/README.md, docs/coding-agent/assets/agent.smolfile, docs/credentials/README.md, docs/credentials/SKILL.md, docs/credentials/references/traps.md, docs/throwaway-machine/README.md, docs/throwaway-machine/references/traps.md, docs/branch-and-checkpoint/README.md, docs/branch-and-checkpoint/references/scheduling.md, docs/llms.txt, .oss-scanner/threat_model.md, docs/dev-env/README.md, docs/teardown/README.md, docs/local-api/README.md, docs/pause-resume.md, docs/incremental-checkpoints.md, crates/smolvm-network/src/egress.rs]
deepened: 2026-11-16
---
A library-embeddable microVM runtime (libkrun) marketed as branchable sandboxes for AI agents: per-workload VMs with their own kernel, egress allowlists, host-side credential substitution, live branching and checkpoints, and agent-facing skill packets as docs.

## Items

### 1. technique: Agents get a credential they can use but never read: the guest env holds an opaque placeholder; a host-side TLS interceptor swaps it for the real value only in request headers to bound hosts, refusing placeholders elsewhere.
file: `crates/smolvm-credentials/src/intercept.rs`
> //! 3. if some binding covers that host, terminates TLS with a leaf minted by
> //!    the machine CA, serves HTTP/1.1, replaces the placeholder with the value
> //!    the resolver returns, and forwards the request over a verified TLS
> //!    connection to the destination IP the guest chose;
> //! 4. otherwise splices the raw bytes to the destination untouched.
> //!
> //! Only the placeholder is replaced; the guest supplies `Bearer ` or any other
> //! surrounding syntax. A placeholder anywhere other than an ordinary request
> //! header is refused so it can never travel upstream unreplaced.
file: `docs/credential-substitution.md`
> Those inject the plaintext into the guest environment: convenient, but a
> compromised workload can read and exfiltrate it. A credential binding gives
> the workload the *ability to use* the value at named hosts and nothing else.

### 2. instance: The repo states its own limit: substitution is not data-loss prevention, an upstream can echo the credential back in its response body. (unmeasured)
file: `docs/credential-substitution.md`
> - An upstream can still return a credential in its response body. This is
>   substitution, not data-loss prevention.

### 3. technique: Mediated egress: every guest TCP flow is sent with its first bytes (up to 8 KiB, 100 ms) to a host loopback decider that answers allow, deny or redirect; an unreachable decider denies the flow and is audited.
file: `docs/mediated-egress.md`
> Mediated egress lets a Linux or macOS host decide each guest TCP flow before smolvm opens an upstream connection. The host's virtio-net gateway identifies the VM launch, destination, and up to 8 KiB of first application bytes to a loopback decider. The decider returns **allow direct**, **deny**, or **redirect**.
file: `docs/mediated-egress.md`
> The gateway collects the flow's opening bytes for up to 100 ms before asking: one whole TLS record (so a ClientHello split across segments still carries its SNI), the full headers of an HTTP request, or the first segment of any other protocol, capped at 8 KiB. A server-speaks-first protocol is never held longer than 100 ms. Broker connection and decision failures deny the flow.
file: `crates/smolvm-network/src/tcp_relay.rs`
> audit.record_decision("tcp", "deny", &destination, "broker_unavailable");

### 4. idea: A sandbox only provides the boundary; every mount, port, allowed host and forwarded secret is a capability handed to the workload, so give an untrusted agent only what it needs.
file: `README.md`
> Safety is a shared responsibility. smolvm provides the boundary: a separate VM and kernel for every workload, with nothing reaching the host unless you allow it. You decide what crosses that boundary. Every folder you mount, port you open, host you allow, and secret or SSH agent you forward becomes something the workload can use, so give an untrusted workload only what it needs.

### 5. instance: Run a coding agent in skip-permissions mode inside a persistent VM with the project mounted, API keys passed as host references never written to the machine record, optionally blocking private network ranges. (unmeasured)
file: `docs/coding-agent/SKILL.md`
> **2. Create and start the machine.** Pass API keys as references so they are read from your host
> at launch, never written to the machine record:
file: `docs/coding-agent/SKILL.md`
> smolvm machine exec --name agent -it -- claude --dangerously-skip-permissions
file: `docs/coding-agent/SKILL.md`
> - To keep the agent off your LAN and the host's ports, add `block_private = true` under
>   `[network]` (from v1.28.1). See `README.md`.

### 6. instance: Docs written as agent skill packets: each task has README facts plus a SKILL.md procedure whose first step is a read-only preflight printing result=ready, stamped with the release and platform it last ran on; no CI runs them. (unmeasured)
file: `docs/README.md`
> A skill packet is a tested procedure for one task and links the
> reference page it builds on. Each folder below is one: a `README.md` with the facts and why they
> hold, and a `SKILL.md` an agent can follow, with its own `scripts/` and `references/`.
> Each packet's `SKILL.md` opens with the release and platforms it last ran on. No CI runs the packet scripts.
file: `docs/README.md`
> Find the task, then run its packet's first step: a read-only check that ends in `result=ready`
file: `docs/throwaway-machine/SKILL.md`
> **If you have no script to isolate, make one.** A file that reads a path under `/workspace`, tries
> to create a file there, and tries to fetch a URL proves all three properties in one run, and the
> three lines it prints are the evidence. An agent with an empty directory and no fixture stopped and
> asked the user instead of building one.

### 7. instance: Fan-out from a warm branch point: the workload marks where to fork after setup, and each live copy-on-write child continues with its own index and batch identity in the environment. (unmeasured)
file: `docs/branching.md`
> To fan out many children from one checkpoint, the source's workload marks the
> point to take it by running `smolvm-branch-ready` once its setup is done, and
> names the program each child should run after it.
file: `docs/branching.md`
> `episode.py` starts in each child with `SMOLVM_BRANCH_NAME`,
> `SMOLVM_BRANCH_INDEX`, `SMOLVM_BRANCH_BATCH_ID`, and `SMOLVM_BRANCH_BATCH_SIZE`
> set, plus any `--env` the branch command passed.

### 8. finding: Forking a warm VM is sub-second only with a small disk: a minimal golden forks in 0.2 s, but one with a 14 GB baked venv and model on a 30 GB disk takes about 26–30 s, disk-bound rather than GPU-bound.
file: `demo/BENCHMARKS.md`
> > 1. **Fork time.** The sub-second fork figures (0.43/0.45 s) are the RAM+GPU
> >    clone (CoW memfd + CUDA state) on a golden with a **minimal disk**. Fork
> >    time also includes provisioning the clone's disk, which scales with the
> >    golden's on-disk size: a minimal golden forks in **0.2 s**, but a golden
> >    with a 14 GB baked venv+model on a 30 GB disk takes **~26–30 s** (disk-
> >    bound, not GPU — the CUDA 7B clone alone is still sub-second, confirmed by
> >    a no-CUDA control at the same 26–30 s). The RAM/GPU innovation is fast;
> >    packing large data onto the *forkable* disk is what's slow (a smolvm
> >    fork-disk optimization opportunity — clone boot appears to scan the large
> >    filesystem). Keep the forkable golden's disk small.
limits: correction dated 2026-07-21 to earlier claims; smolvm v1.6.13 + PR #681; RTX 3070, A100 and H100 hosts; some golden load times included a model download

### 9. technique: The egress floor is chosen once per policy from deployment context: local default denies cloud metadata and the host's loopback (a confused-deputy path to host services); fleet mode denies internal ranges too, and an explicit override keeps it fail-closed.
file: `crates/smolvm-network/src/egress.rs`
>     /// Local DEFAULT: deny the cloud-metadata link-local range
>     /// (`169.254.0.0/16`, incl. `169.254.169.254`) AND the host's own loopback
>     /// (`127.0.0.0/8`, `::1`, `0.0.0.0`/`::`). A guest reaching `127.0.0.1`
>     /// means "myself", but the gateway would forward it to the HOST's loopback —
>     /// a confused-deputy path onto host debuggers, Docker, and local databases.
file: `crates/smolvm-network/src/egress.rs`
>     // Explicit override wins (highest precedence). A multi-tenant node sets
>     // `SMOLVM_EGRESS_FLOOR=strict` so the floor is fail-closed and never
>     // silently degrades to metadata-only if `SMOLVM_PUBLISH_ADDR` is missing
>     // from the environment (a dropped unit override, a new provisioner, or a
>     // manual launch must NOT quietly expose the host LAN / control plane /
>     // co-tenants to a guest). `metadata`/`off` allow a deliberate downgrade.
file: `docs/coding-agent/README.md`
> Cloud metadata stays blocked in every mode.
Note: the docs say metadata is blocked in every mode; the code has an `Off` floor (`SMOLVM_EGRESS_ALLOW_PRIVATE=1`) that floors nothing.

### 10. finding: Read-only mounts and agent forwarding do not protect secrets from sandboxed code: a guest given ~/.ssh read-only printed the private key, and with --ssh-agent a guest listed the forwarded key's fingerprint and could request signatures.
file: `docs/throwaway-machine/README.md`
> Never mount `/`, `$HOME` or `~/.ssh` into a machine running untrusted code. Read-only does not
> protect a secret: on v1.23.1 a guest given `-v "$HOME/.ssh:/mnt/ssh:ro"` listed the key files and
> printed `-----BEGIN OPENSSH PRIVATE KEY-----` from the private one (a dummy key in a scratch
> `HOME`).
file: `docs/throwaway-machine/README.md`
> Leave `--ssh-agent` off unless the work needs your SSH identity. The key stays on the host, but any
> process in the guest can ask the agent to sign with it: with a dummy key loaded,
limits: v1.23.1, dummy key in a scratch HOME; single observation, host OS not stated for the mount test.

### 11. idea: Sandbox denials that surface as ordinary errors misdirect the agent: a blocked host reads as a DNS failure, and the CLI's own hint says to enable the network, which quietly turns an offline run into a networked one.
file: `docs/throwaway-machine/references/traps.md`
> With `--allow-host example.com`, reaching `pypi.org` fails as `wget: bad address 'pypi.org'`.
> Nothing says "denied by policy". Do not spend time debugging the guest's resolver.
file: `docs/throwaway-machine/references/traps.md`
> The CLI's own hint points at re-opening the network, which is the opposite of what an isolated run wants.
> Adding `--net` here is how an offline run quietly becomes a networked one.

### 12. idea: A check that a secret stayed out of a sandbox must not interpolate the secret into the command, since host-side command logs then hold it; pass it on standard input instead.
file: `docs/credentials/references/traps.md`
> `machine exec` commands are written to the machine's console log on the host, `agent-console.log`
> in its data directory. A containment check that ran
> `smolvm machine exec -- sh -c "grep -r \"$VALUE\" /proc/*/environ ..."` put the value into that log
> and then found it in the machine's record. Pass it on standard input, as
> `scripts/verify-containment.sh` does

### 13. finding: Credential substitution only covers HTTPS on port 443: a plain http:// request to the bound host passed through and was answered 200, so a placeholder sent that way reaches the server literally; a binding also cannot widen network reach.
file: `docs/credentials/references/traps.md`
> A plain `http://` request to the bound host went straight through and was answered `200`. A
> placeholder sent that way would reach the server as the literal string. Only port 443 is
> intercepted.
file: `docs/credentials/references/traps.md`
> The last is a machine with `--allow-host example.org` and a credential for `example.com`: a
> credential never widens what the machine may reach.
limits: measured on v1.18.2 on 2026-09-24 on macOS arm64 and Linux aarch64 with a random throwaway value; the create-time refusals on v1.22.2.

### 14. finding: Interrupting a wrapper script did not stop the sandbox: with the CLI backgrounded by a non-interactive shell (SIGINT ignored), Ctrl-C to the wrapper left CLI and VM running; the packet records the VM pid and cancels by pid rather than trusting interrupts.
file: `docs/throwaway-machine/references/traps.md`
> `cleanup.sh --cancel --purge` cleared every survivor with `result=clean`. The wrapper rows are
> `run.sh`'s own doing: it starts the CLI with `&`, and a non-interactive shell starts a background
> command with `SIGINT` ignored.
file: `docs/throwaway-machine/references/traps.md`
> **Do not rely on an interrupt to cancel a run.** `run.sh` records the VM's pid on both routes
> because the difference is a boot-path detail that has changed between releases, and because
> interrupting the *wrapper* rather than the CLI leaves the CLI and its VM running, on v1.20.2 as
> before.
file: `docs/throwaway-machine/references/traps.md`
> A successful `machine run` returns **before** its ephemeral entry retires. Asserting an empty
> machine list immediately fails on a healthy host, and it is the single most likely false failure in
> a scripted run.
limits: v1.20.2, measured 2026-09-29 on macOS 27.0.1 arm64 and Ubuntu 24.04 aarch64 with a `sleep 600` workload; behaviour differs by release and boot route.

### 15. finding: Self-hosted agent workspaces (Amp orbs) on smolvm: spawn 2.9 s, pause 0.6–0.7 s, resume 0.9 s, delete 31 ms on an own x86_64 host; a file and a background process survived pause and resume, and repeated operations were idempotent.
file: `examples/amp-orbs/README.md`
> | spawn a new orb | 2.9 s | 3.5 s |
> | pause | 0.6–0.7 s | 4.2–5.0 s |
> | spawn a paused orb (resume) | 0.9 s | 2.6 s |
> | delete | 31 ms | 0.7 s |
file: `examples/amp-orbs/README.md`
> On both, a file written in the orb and a background process started in it
> were still there after pause and resume, and every operation repeated
> succeeded without changing anything.
limits: smolvm 1.31.1 on an x86_64 Linux host with the image already pulled (second column smol cloud); number of runs not stated.

### 16. finding: A coding-agent VM whose init installs the agents once: first start 27 s with the image pulled and 191 s with a cold pull; a restart took under a second with both agents still installed.
file: `docs/coding-agent/README.md`
> On Linux x86_64 with v1.27.4, `node:22-bookworm-slim`: the first start, which runs `init`, took
> 27 s with the image already pulled and 191 s with a cold pull on top; a restart took under a
> second with both agents still installed (OpenCode 1.19.0, Claude Code 2.1.300).
file: `docs/coding-agent/README.md`
> On macOS arm64 with v1.29.0, the same Smolfile: the first start took 28 s with the image already
> pulled and 51 s with a cold pull; a restart took under a second with both agents still installed
limits: single measurement per platform; v1.27.4 Linux x86_64 and v1.29.0 macOS arm64.

### 17. idea: When an agent drives a sandbox over an API, transport success is not task success: a failed guest command still returns HTTP 200 with the exit code in the body, and an upload can return 200 for a file that is then unreadable.
file: `docs/local-api/README.md`
> - **A guest command that failed still returns HTTP 200.** The body carries `exitCode`; assert that,
>   not the status.
file: `docs/local-api/README.md`
> - **Upload after the workload container is running, never before.** An upload before it returned
>   200 with a resolved path and a byte count for a file that was then unreadable.

### 18. instance: The repo ships a threat model written for an automated LLM security scanner: attacker-controlled inputs mapped to files, components ranked by importance, a severity rubric, and what not to report. (unmeasured)
file: `.oss-scanner/threat_model.md`
> This file is read by Anthropic's OSS Scanner before it audits the repository. It restates
> `SECURITY.md` and `docs/security-model.md` in the form the scanner asks for; those two files
> are authoritative where they differ.
file: `.oss-scanner/threat_model.md`
> - Do not report that the HTTP API is unauthenticated, that `--volume` exposes the host
>   directory, or that secrets are visible in the workload's environment; these are documented.
