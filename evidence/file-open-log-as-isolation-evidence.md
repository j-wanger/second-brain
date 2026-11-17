---
name: Log every path the agent opens as isolation evidence
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Where every file operation passes through a host-side provider, wrap it to log each path the agent opened, a direct probe of whether it read a file it should not, rather than a scan of shell commands.

## Sources
- notes/items/gh-earendil-works-gondolin.md: proposed by the note from the FUSE provider design; not built
- notes/items/gh-eunomia-bpf-agentsight.md: the note proposes a kernel file-open manifest per run (security_file_open with the real path, scoped to the agent's cgroup, deduped by inode); Linux only, needs root eBPF, not built

## History
- 2026-11-16 b63: created from Gondolin
- 2026-11-17 b77: Sources line from AgentSight
