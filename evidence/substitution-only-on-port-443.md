---
name: Credential substitution covered only HTTPS on port 443
kind: finding
attached_to:
  - {to: credentials-held-by-proxy, as: evidence-}
---
A host proxy swapping secret placeholders intercepted only port 443: a plain http:// request to the bound host passed straight through and got 200, so a placeholder sent that way reaches the server as a literal string.

## Sources
- sources/repos/smol-machines__smolvm.md: docs/credentials/references/traps.md; measured on v1.18.2 on macOS arm64 and Linux aarch64 with a random throwaway value; a credential binding also never widened which hosts the machine could reach

## History
- 2026-11-18 b157: created from the smolvm repo study
- 2026-11-18 f-b157: verifier b157 (log 20853), owner ruling: the real value still never enters the guest, so this limits the proxy technique's coverage, not keep-private-values-out-of-context; moved to credentials-held-by-proxy as evidence-
