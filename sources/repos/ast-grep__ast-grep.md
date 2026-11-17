---
repo: ast-grep__ast-grep
url: https://github.com/ast-grep/ast-grep
commit: e83806463b5fb5c34dd7808e82f4c8ae52333f52
studied: 2026-11-16
files_read: [README.md, .github/copilot-instructions.md, CHANGELOG.md, crates/outline/src/lib.rs, crates/outline/src/model.rs, crates/outline/src/options.rs, crates/cli/src/outline.rs]
---
Rust CLI for structural code search, lint and rewrite that matches tree-sitter AST nodes with code-like patterns; it also has an `outline` command that prints file and module structure at selectable levels of detail. It is a general developer tool with no agent code; its relevance is as a code-navigation primitive and as one example of an agent instruction file.

## Items

### 1. technique: A code outline command lowers its detail as the input grows: a single file gets signatures plus member-name digests, a directory gets one grouped name line per symbol type per file, and the model stops at item/member level with no reference graph
file: `crates/cli/src/outline.rs`
> enum OutlineView {
>   /// Use `digest` for file or stdin input, `names` when any directory is given.
>   Auto,
>   /// One grouped name line per symbol type for each file.
>   Names,
>   /// One source/signature line per top-level item.
>   Signatures,
>   /// Signatures plus compact member name digests.
>   Digest,
>   /// Signatures plus one source/signature line per direct member.
>   Expanded,
> }
file: `crates/outline/src/model.rs`
> //! The model intentionally stops at this item/member boundary. It preserves the
> //! source shape needed for navigation and filtering, but does not try to build a
> //! semantic graph of references, inheritance, or implemented protocols.

### 2. instance: The repo's coding-agent instruction file lists how long each build and test command takes and tells the agent never to cancel them and which timeout to set, so an agent does not kill a slow but healthy command (unmeasured)
file: `.github/copilot-instructions.md`
> - Debug build: `cargo build` - takes 42 seconds. **NEVER CANCEL.** Set timeout to 120+ seconds.
> - Release build: `cargo build --release` - takes 2m 26s. **NEVER CANCEL.** Set timeout to 180+ seconds.
file: `.github/copilot-instructions.md`
> - **CRITICAL:** Builds can take 2+ minutes - **NEVER CANCEL** build or test commands
> - Set timeouts: Debug build (120s+), Release build (180s+), Tests (120s+), Clippy (60s+)
