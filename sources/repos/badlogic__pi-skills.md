---
repo: badlogic__pi-skills
url: https://github.com/badlogic/pi-skills
commit: 90bb51cae36515a648515b633a81c0c6efc8c74d
studied: 2026-11-16
files_read: [README.md, brave-search/SKILL.md, brave-search/search.js, brave-search/content.js, browser-tools/SKILL.md, browser-tools/browser-content.js, browser-tools/browser-pick.js, browser-tools/browser-screenshot.js, gccli/SKILL.md, gdcli/SKILL.md, gmcli/SKILL.md, transcribe/SKILL.md, vscode/SKILL.md, youtube-transcript/SKILL.md]
---
A set of agent skills (SKILL.md plus small CLI scripts) for web search, Chrome DevTools browser control, Google Workspace CLIs, transcription and diffs, written for pi-coding-agent and usable from other harnesses.

## Items

### 1. instance: Tools as small CLI scripts plus a SKILL.md with a short agent-facing description and usage, rather than a resident tool server; one skill folder works across several harnesses (unmeasured).
file: `README.md`
> name: skill-name
> description: Short description shown to agent
file: `README.md`
> The `{baseDir}` placeholder is replaced with the skill's directory path at runtime.

### 2. technique: Web pages enter context as cleaned Markdown: Readability extraction, Turndown conversion, whitespace/empty-link cleanup, and in search results each page is cut to 5000 characters.
file: `brave-search/search.js`
> 		if (article && article.content) {
> 			return htmlToMarkdown(article.content).substring(0, 5000);
> 		}
file: `brave-search/content.js`
> 	turndown.addRule("removeEmptyLinks", {
> 		filter: (node) => node.nodeName === "A" && !node.textContent?.trim(),
> 		replacement: () => "",
> 	});

### 3. instance: Browser efficiency guidance for agents: read the DOM instead of taking screenshots, and batch several interactions into one eval call (unmeasured).
file: `browser-tools/SKILL.md`
> **Don't** take screenshots to see page state. **Do** parse the DOM directly:
file: `browser-tools/SKILL.md`
> **Don't** make separate calls for each click. **Do** batch them:

### 4. technique: Human-in-the-loop element picker: the user clicks elements in the live page and the agent gets back selectors plus a parent chain, with text cut to 200 chars and HTML to 500.
file: `browser-tools/browser-pick.js`
> 						text: el.textContent?.trim().slice(0, 200) || null,
> 						html: el.outerHTML.slice(0, 500),
> 						parents: parents.join(" > "),
file: `browser-tools/SKILL.md`
> **IMPORTANT**: Use this tool when the user wants to select specific DOM elements on the page. This launches an interactive picker that lets the user click elements to select them. The user can select multiple elements (Cmd/Ctrl+Click) and press Enter when done. The tool returns CSS selectors for the selected elements.

### 5. technique: Screenshots are written to a temp file and only the path is printed, so the image enters context only if the agent chooses to open it.
file: `browser-tools/browser-screenshot.js`
> const filepath = join(tmpdir(), filename);
> 
> await p.screenshot({ path: filepath });
> 
> console.log(filepath);
