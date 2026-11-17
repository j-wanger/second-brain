---
repo: smol-machines__smolvm
url: https://github.com/smol-machines/smolvm
commit: a383dd4a50b290f516c36ab6ec900a60e228d8a7
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/README.md, docs/credential-substitution.md, docs/mediated-egress.md, docs/branching.md, docs/coding-agent/SKILL.md, docs/throwaway-machine/SKILL.md, crates/smolvm-credentials/src/intercept.rs, crates/smolvm-network/src/tcp_relay.rs, bench/RESULTS.md, demo/BENCHMARKS.md]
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
