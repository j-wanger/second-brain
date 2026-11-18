---
name: Capture agent model traffic in plaintext at the TLS library
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
Capture an agent's model traffic from outside its process with eBPF uprobes on SSL_read and SSL_write; for stripped, statically linked runtimes, find those functions by a byte-prologue search and attach by offset.

## Sources
- sources/repos/eunomia-bpf__agentsight.md: bpf/sslsniff.c, BoringSSL prologue search for a Bun-built agent binary

## History
- 2026-11-17 b124: created from the AgentSight repo study
