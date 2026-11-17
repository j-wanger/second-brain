---
repo: gmu-swe__deflaker
url: https://github.com/gmu-swe/deflaker
commit: cbe96bf0c4702de134015f8080fe025a55cd998f
studied: 2026-11-16
files_read: [README.md, maven-plugin/src/main/java/org/deflaker/maven/DeflakerReportingMojo.java]
---
DeFlaker is a Maven extension (research tool) that labels a failing test as flaky when coverage shows the test executed none of the code changed in the latest diff, and optionally confirms flakiness by rerunning failed tests in the same and in a fresh JVM.

## Items

### 1. technique: Attribute a test failure to a change via diff coverage: a failing test that executed no changed line is reported as flaky instead of as a regression, with no rerun needed.
file: `README.md`
> By default, DeFlaker computes the diff between the repository HEAD and its parent.
file: `maven-plugin/src/main/java/org/deflaker/maven/DeflakerReportingMojo.java`
> 	private void logFlaky(String fullClassName) {
> 		logWarn("FLAKY>> Test " + fullClassName + " failed, but did not appear to run any changed code");
> 	}
file: `maven-plugin/src/main/java/org/deflaker/maven/DeflakerReportingMojo.java`
> 	private void logFailed(String fullClassName, String debug) {
> 		logWarn("Test " + fullClassName + " failed, perhaps due to relevant changed code:\n" + debug);

### 2. technique: Confirm flakiness by rerunning a failed test both in the same JVM and in a fresh JVM; a test that failed first and later passed in either is marked flaky, and which environment recovered is reported.
file: `maven-plugin/src/main/java/org/deflaker/maven/DeflakerReportingMojo.java`
> 						if(tr.nPassedFreshJVM > 0 && tr.nPassedOriginalJVM > 0)
> 						{
> 							logWarn("FLAKY>> Test " + testKey + " was found to be flaky by rerunning it in both the same and also a fresh JVM! It failed the first time, then eventually passed (both in the same, and in the fresh JVM).");
