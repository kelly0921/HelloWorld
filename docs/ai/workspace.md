# Shared agent workspace: HelloWorld

Migration date: December 29, 2026. Historical CodePath Android prework; keep its original behavior and archived purpose.

## Plan prepared before edits

Preserve master b712945adfd852879cd7fb6eeeb08f3c3b087b58 at backup/ai-workspace-2026-12-29; inspect the original toolchain; add concise shared instructions and an explicit prerequisite/build command; record actual results. No app, Gradle, dependency, signing, IDE or hosting changes.

## Research applied

- [Claude Code best practices](https://code.claude.com/docs/en/best-practices) and the [AGENTS.md discussion](https://github.com/anthropics/claude-code/issues/995): keep one short shared instruction file, imported by CLAUDE.md, with reproducible checks.
- [Android Gradle plugin 7.2 compatibility](https://developer.android.com/build/releases/agp-7-2-0-release-notes): JDK 11, Gradle 7.3.3 and SDK build-tools 30.0.3 are the documented reference versions.
- [Gradle 7.3.3 release notes](https://docs.gradle.org/7.3.3/release-notes.html): supports running on Java 17; use the original wrapper rather than a globally upgraded Gradle.

The repository specifies AGP 7.2.2, Kotlin 1.6.10, compile/target SDK 32, minimum SDK 23 and Java/Kotlin source target 1.8. Java source target 1.8 is not the JDK used to run Gradle.

## Environment

Use Android Studio with a compatible Gradle JDK (reference JDK 11), SDK platform android-32 and build-tools 30.0.3. Keep the wrapper at 7.3.3. Set JAVA_HOME to the chosen JDK and ANDROID_HOME or ANDROID_SDK_ROOT to the local SDK. Existing local.properties can supply sdk.dir, but this helper deliberately requires an environment variable for an explicit, portable preflight. Owner-controlled SDK installation/license acceptance and any emulator setup remain local prerequisites; this script performs neither.

```text
python scripts/agent-check.py --static
python scripts/agent-check.py
```

Python 3.9+ is only the helper runtime. Static mode parses Android XML. Full mode checks JDK 11–17, SDK32, build-tools30.0.3 and wrapper presence, then runs assembleDebug, testDebugUnitTest and lintDebug with no daemon. Windows uses gradlew.bat; Unix invokes the original non-executable wrapper through bash. Missing prerequisites exit 2. Neither mode publishes or installs on a device.

Operator validation on Linux: all 12 Android XML files parse. Full check correctly exits 2 because this environment has JDK 21 and no Android SDK configured. The original wrapper JAR is present; no Gradle build, unit/lint task or APK is claimed. A successful build still requires a separate emulator/device check for the image, button and Toast. No hosted CI existed in the baseline. Keep all original source, walkthrough and branches.
