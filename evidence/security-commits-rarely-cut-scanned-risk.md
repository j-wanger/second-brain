---
name: Security-motivated skill commits rarely lowered scanned risk
kind: finding
attached_to:
  - {to: judge-a-change-by-its-measured-effect, as: evidence+}
---
Of 876 security-motivated skill commits, scanners saw fewer high risks after only 15.2% (Cisco) and 10.8% (Snyk), and more after 12.5% and 7.3%.

## Sources
- notes/items/arxiv-org-abs-2611-04456.md: unchanged may mean the scanner cannot see the fix, not that the fix failed

## History
- 2026-11-16 b64: created from the GitHub skill-evolution mining study
- 2026-11-17 f-b64: moved from compare-like-windows to the new idea judge-a-change-by-its-measured-effect (verifier b64, log 9911): it says nothing about whether before and after windows were comparable
