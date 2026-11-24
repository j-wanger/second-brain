This is the installer's single path resolver. `tildeify` is used by the session-start roster notice and by path-bearing refusal messages to show a path under the user's home folder as `~/...`, so those messages never print the absolute home path; the paths it receives come from environment variables such as `PI_CODING_AGENT_DIR`, from config and from the file system. The package runs on macOS, Windows and Linux.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-setup/lib/paths.mjs` lines 17-29

```js
// Where everything lives. One resolver so `install` and `doctor` can never disagree, and so
// every test can point the whole installer at a temp home with `--home`.
import * as os from "node:os";
import * as path from "node:path";
import { fileURLToPath } from "node:url";
import { piAgentDir, piAgentDirIsCwdRelative } from "../../nana-pack/lib/agent-dir.mjs";

/** <repo>/packages/nana-setup — the files this package ships. */
export const pkgRoot = path.resolve(fileURLToPath(new URL(".", import.meta.url)), "..");
/** <repo> — the install root: what gets registered with pi and referenced from settings.json. */
export const repoRoot = path.resolve(pkgRoot, "..", "..");

export const DESK_LABEL = "com.nana.pi-desk";
```

`packages/nana-setup/lib/paths.mjs` lines 96-107

```js
/** Test seam: NANA_SETUP_PLATFORM lets the win32 branches be exercised on a Mac. */
export function platform() {
	return process.env.NANA_SETUP_PLATFORM || process.platform;
}

export function tildeify(p) {
	// HOME (or USERPROFILE) ending in a separator — a trailing "/" on POSIX, "\" on win32 — must
	// not block the rewrite: os.homedir() returns the env var verbatim, so a doubled separator
	// (h + path.sep) would never match p's single one (R-1204).
	const h = os.homedir().replace(/[\\/]+$/, "");
	return p === h || p.startsWith(h + path.sep) ? "~" + p.slice(h.length) : p;
}
```
