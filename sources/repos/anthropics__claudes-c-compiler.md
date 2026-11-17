---
repo: anthropics__claudes-c-compiler
url: https://github.com/anthropics/claudes-c-compiler
commit: 6f1b99acb2f4ec2414592136c2009fe7713deec3
studied: 2026-11-16
files_read: [README.md, DESIGN_DOC.md, current_tasks/fix_dash.txt, current_tasks/fix_pcre2_stack_frame_bloat.txt, current_tasks/implement_string_literal_deduplication.txt, ideas/docs_verified_2026_01_29.txt, projects/cleanup_code_quality.txt]
---
A C compiler in Rust (frontend, SSA IR, optimizer, four backends, assembler, linker) written by Claude agents against human-written tests; the repo is the output, and the agent harness itself is not included. Its agent interest is the reported outcome and the coordination files the agents left behind.

## Items

### 1. finding: A compiler written entirely by Claude Opus 4.6, steered only by human-written tests, builds real C projects with no external toolchain, including PostgreSQL (all 237 regression tests), the Linux kernel, and FFmpeg (all 7331 FATE checkasm tests on x86-64 and AArch64).
file: `README.md`
> Note: With the exception of this one paragraph that was written by a human, 100% of the code and documentation in this repository was written by Claude Opus 4.6. A human guided some of this process by writing test cases that Claude was told to pass, but never interactively pair-programmed with Claude to debug or to provide feedback on code quality.
file: `README.md`
> The compiler can build real-world C codebases across all four architectures,
> including the Linux kernel. Projects that compile and pass their test suites
> include PostgreSQL (all 237 regression tests), SQLite, QuickJS, zlib, Lua,
> libsodium, libpng, jq, libjpeg-turbo, mbedTLS, libuv, Redis, libffi, musl,
> TCC, and DOOM — all using the fully standalone assembler and linker with no
> external toolchain. Over 150 additional projects have also been built
> successfully, including FFmpeg (all 7331 FATE checkasm tests on x86-64 and
> AArch64), GNU coreutils, Busybox, CPython, QEMU, and LuaJIT.
limits: The status section is itself agent-written; the human note says "None of it has been validated for correctness", it was built and tried only on a Linux host, and "The docs may be wrong and make claims that are false." All optimization levels run the same pipeline; harness, cost and agent count are not in the repo (deferred to the blog post).

### 2. instance: Parallel agents coordinate through plain files in the repo: a current_tasks/ file per claimed task with its plan and a Started date, plus ideas/ and projects/ backlogs for later work (unmeasured).
file: `current_tasks/fix_dash.txt`
> Fixing dash project for riscv target.
> dash is a POSIX shell. FAIL on riscv, PASS on x86/i686/arm.
> Started: 2026-02-05
file: `current_tasks/fix_pcre2_stack_frame_bloat.txt`
> Fix: Enable 4-byte stack slots for small values (I8, U8, I16, U16, I32, U32, F32) on
> x86-64. This requires updating:
file: `projects/cleanup_code_quality.txt`
> Code Quality Cleanup Backlog
> ============================
> 
> Items a Rust expert would flag, roughly ordered by impact:

### 3. instance: Agent-written documentation drifted from the code it described, and a dedicated audit pass checked every README against the source and recorded the false claims it fixed (unmeasured).
file: `ideas/docs_verified_2026_01_29.txt`
> All README.md files have been systematically verified against the actual
> source code. This file tracks what was checked and what was fixed.
file: `ideas/docs_verified_2026_01_29.txt`
>   - Fixed false claim "Assembly and linking currently delegate to GNU toolchain"
>   - Removed "External toolchain required" from Known Limitations
