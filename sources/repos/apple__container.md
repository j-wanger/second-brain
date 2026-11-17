---
repo: apple__container
url: https://github.com/apple/container
commit: 60569e5294ede91f279706ea63cbd7f0b2c1b8b8
studied: 2026-11-16
files_read: [README.md, docs/technical-overview.md, skills/README.md, skills/container/SKILL.md]
---
A Swift CLI and service stack that runs OCI Linux containers on Apple silicon Macs, one lightweight VM per container; it ships an agent skill that teaches coding agents its command surface.

## Items

### 1. idea: A skill for a CLI should target where the model's prior from a similar tool misleads it, and send it to --help rather than listing flags that drift
file: `skills/README.md`
> Document command *names* and behavior that surprises people. Do not paste exhaustive flag
> lists — they drift. `container <command> --help` is authoritative, and the skill tells the
> agent to use it.
file: `skills/container/SKILL.md`
> **Never infer a subcommand from Docker. Run `container <group> --help` and use what it lists.**
> Wrong commands here are plausible inventions, not typos.

### 2. instance: The skill warns the agent that a misnamed subcommand surfaces as a misleading service error, so it checks the name before restarting anything (unmeasured)
file: `skills/container/SKILL.md`
> An unrecognized subcommand falls through to the plugin loader, so it reports a *service*
> problem rather than a naming one — `container images` prints `Error: Plugins are unavailable.
> Start the container system services and retry`. Check the name before restarting anything; only
> trust that message when `container system status` also reports the service down.

### 3. instance: Keep the always-loaded SKILL.md short and push detail into references/ (unmeasured)
file: `skills/README.md`
> `skills/container/SKILL.md` is the always-loaded surface, so keep it short and put detail in
> `skills/container/references/`.

### 4. instance: One lightweight VM per container gives full-VM isolation and mounts only the data each workload needs, instead of a shared VM holding every mount (unmeasured)
file: `docs/technical-overview.md`
> - Security: Each container has the isolation properties of a full VM, using a minimal set of core utilities and dynamic libraries to reduce resource utilization and attack surface.
> - Privacy: When sharing host data using `container`, you mount only necessary data into each VM. With a shared VM, you need to mount all data that you may ever want to use into the VM, so that it can be mounted selectively into containers.
