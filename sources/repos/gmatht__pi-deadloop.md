---
repo: gmatht__pi-deadloop
url: https://github.com/gmatht/pi-deadloop
commit: a083c0aebf77a124d615cab5262635a64b96dfb4
studied: 2026-11-16
files_read: [package.json, index.ts]
---
A single-file extension for the pi coding agent that watches a sliding window of turns for loop patterns (repeated tool sequences, stagnant reasoning, repeated file reads, search spirals, repeated paragraphs) and steers the agent with a "loop detected" message.

## Items

### 1. technique: On each turn end, record thinking, text and tool-call fingerprints into a 10-turn sliding window and run loop detectors once 4 turns are present
file: `index.ts`
> const DEFAULT_CONFIG: LoopDetectConfig = {
> 	windowSize: 10,
file: `index.ts`
> 		// Sliding window
> 		turnWindow.push(rec);
> 		while (turnWindow.length > config.windowSize) turnWindow.shift();
> 
> 		// Run detections
> 		if (turnWindow.length >= 4) {

### 2. technique: Tool-repetition detector flattens tool calls into name(arg-summary) strings and flags a pattern of length 2 or 3 repeated 3 times
file: `index.ts`
> 	// Try pattern lengths 2 and 3
> 	for (const pLen of [2, 3]) {
> 		for (let s = 0; s <= seq.length - pLen * config.repeatPatternMinReps; s++) {
file: `index.ts`
> 	repeatPatternMinReps: 3,

### 3. technique: Stuck-reasoning detector normalises thinking text (code, paths, short words removed) and flags 4 consecutive turns whose word-set Jaccard similarity is at least 0.85 (its doc comment says 0.75)
file: `index.ts`
> /** Jaccard similarity on word sets */
> function similarity(a: string, b: string): number {
file: `index.ts`
> 	reasoningStuckThreshold: 4,
> 	reasoningStuckThresholdSimilarity: 0.85,
file: `index.ts`
> 	/** Jaccard similarity threshold for reasoning stagnation (0-1). Default: 0.75 */

### 4. technique: Read-repetition flags a file read 4 or more times in the window; search-spiral flags one pattern searched in 3 or more paths, or 3 consecutive searches with strictly growing patterns
file: `index.ts`
> /** Detect the same file being read 4+ times across the turn window.
>  *  Catches the "I need to read more context" loop where the agent re-examines
>  *  the same source file repeatedly without making changes. Threshold deliberately set to 4+ to avoid false positives from legitimate research. */
file: `index.ts`
> 	// Check 1: Same normalized pattern, 3+ different paths → O(n)
file: `index.ts`
> 		if (n1.length < n2.length && n2.length < n3.length &&

### 5. technique: On detection, drop the offending turns from the window and inject a steering message naming the loop with turn details and telling the agent to try a fundamentally different strategy
file: `index.ts`
> 	// Prune the window to remove only the problematic turns
> 	const maxRemoveUntil = Math.max(...findings.map(f => f.removeTurnsUntil));
file: `index.ts`
> 		"- Stop repeating the same approach\n",
> 		"- Try a fundamentally different strategy\n",
> 		"- Consider if you're asking the right question\n",
file: `index.ts`
> 		{ deliverAs: "steer" },
