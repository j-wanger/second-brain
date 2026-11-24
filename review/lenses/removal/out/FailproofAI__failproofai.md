---
repo: FailproofAI__failproofai
lens: removal
---
## Items

### instance: Dropped falling back to in-process policy evaluation when the enforcement daemon reports a protocol mismatch; a mismatch now denies, because the fallback was a second policy engine reachable by breaking the first (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> A protocol-version mismatch used to fall back to in-process evaluation on the grounds that a daemon which answered is demonstrably alive; that fallback was a second policy engine reachable by breaking the first, so it is gone and a mismatch now denies like any other failure.
file: `CHANGELOG.md`
> A contributor reading only this file had every reason to "restore" the fallback and reintroduce the second reachable policy engine that change existed to eliminate.
