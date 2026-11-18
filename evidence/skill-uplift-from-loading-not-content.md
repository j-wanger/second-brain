---
name: Deleting a skill's guidance left most case scores unchanged
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Deleting sections of a skill's guidance left two case scores at 0.97 (against 0.94) and 1.00 (against 1.00); only the case needing knowledge only the plugin supplies dropped, 1.00 to 0.60. The authors credit loading, not content.

## Sources
- sources/repos/trailofbits__skills.md: plugins/yara-authoring/evals/README.md; Sonnet, 3 cases, 3 runs on the regex grader; case 06 gates skill content, not proof the linter ran

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
