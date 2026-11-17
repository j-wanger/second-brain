---
repo: ghuntley__sup
url: https://github.com/ghuntley/sup
commit: f2711aee801f6641a7c0428feb73ecee6a45073b
studied: 2026-11-16
files_read: [sup/src/main.rs, sup/Cargo.toml, devenv.nix, devenv.yaml, .envrc]
---
A small Rust supervisor that starts one coding-agent loop script per tmux pane, each in its own working directory, tails each agent's log file and restarts the agent when it stalls or hits a fatal error. No README; the code is the whole repo.

## Items

### 1. technique: An external supervisor tails each agent's log and restarts the agent loop (Ctrl-C, cd, rerun) when a line shows context overflow or malformed JSON, treating "context full" as a restart-from-fresh condition.
file: `sup/src/main.rs`
> // Check for specific error patterns
> if line.contains("prompt is too long") || 
> line.contains("after property name in JSON at") || 
> line.contains("exceed context limit:") ||
> line.contains("Shutting down...") {
> info!("Error detected in log: {}", line);
file: `sup/src/main.rs`
> // Send C-c to kill any existing process
> self.send_keys("C-c")?;

### 2. technique: Stall watchdog: once an agent has written any log output, more than 120 seconds without a new log line triggers a restart of that agent's pane.
file: `sup/src/main.rs`
> // If process was active before and now has been inactive for 2+ minutes, restart it
> if had_activity && inactivity_duration > Duration::from_secs(120) {

### 3. instance: Parallel unattended agents are run as N tmux panes (default 4), one repository per pane, each with its own debug log file passed via environment variable. (unmeasured)
file: `sup/src/main.rs`
> /// Number of tmux panes to create
> #[arg(short, long, default_value_t = 4)]
> panes: usize,
file: `sup/src/main.rs`
> let env_vars = format!("export AMP_LOG_FILE={} && export AMP_LOG_LEVEL=debug", self.log_file.display());
