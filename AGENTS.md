# HelloWorld Android prework

Read docs/ai/workspace.md first. Preserve this historical CodePath exercise and its original README/walkthrough.

- Keep AGP 7.2.2, Kotlin 1.6.10, Gradle wrapper 7.3.3 and compileSdk 32. Do not accept IDE upgrade prompts as part of setup.
- Reference build environment: JDK 11, Android SDK platform 32 and build-tools 30.0.3. JDK 21 is not the original wrapper's supported runtime.
- `python scripts/agent-check.py --static` checks XML syntax only. Full check: `python scripts/agent-check.py`; missing prerequisites exit nonzero.
- Hosted `Original Android toolchain` CI supplies the reference build environment. See `docs/ai/toolchain-followup-2026-12-29.md`; require a passing run before claiming build readiness.
- Use master and a new branch; preserve backup branches. Never claim a static check proves an APK build or emulator behavior.
- Do not commit local.properties, signing keys or machine-specific paths. No release signing, publishing, SDK license acceptance or dependency upgrades in migration work.
