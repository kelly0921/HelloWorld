# Original Android toolchain follow-up

## Plan recorded before changes

Base: master `d81f96d7bd216fee8c587dd0cc03da69687e59d7`. Keep the historical application, README, Gradle wrapper, Kotlin/AGP dependencies and backup branches unchanged. The migration established XML syntax only because its container had JDK 21 and no Android SDK.

1. Add a read-only hosted check on Ubuntu 22.04, using the runner's existing SDK installation and license state. Install only platform 32 and build-tools 30.0.3 with closed stdin; do not accept licenses, write license hashes or pipe agreement responses.
2. Select the original reference JDK 11 with the pinned official setup-java action. Invoke the existing prerequisite helper, which builds the debug APK, runs unit tests and lint.
3. Use read-only repository permissions, no persisted checkout credentials, a bounded runtime, and no release signing, device install, publication or secrets.
4. Inspect the hosted logs and current-revision review before merging. Record build versus emulator limitations separately; do not mislabel the existing XML check as runtime validation.

## Research

- [Android Gradle plugin 7.2 compatibility](https://developer.android.com/build/releases/agp-7-2-0-release-notes): JDK 11, Gradle 7.3.3 and build-tools 30.0.3 are the reference combination.
- [Ubuntu 22.04 runner inventory](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2204-Readme.md): the hosted runner supplies Android command-line tooling and SDK environment variables, but its current platform list starts above this app's SDK 32.
- [Runner Android provisioning source](https://github.com/actions/runner-images/blob/main/images/ubuntu/scripts/build/install-android-sdk.sh): the base image provisions the SDK and its license state. Our workflow relies only on that existing state and fails if installation requires a new agreement.
- [Official setup-java](https://github.com/actions/setup-java): pin the published v6 commit and choose Temurin 11 without upgrading project dependencies.

## Receipt

Pending hosted validation. Static XML checks alone remain insufficient. A successful hosted debug build still does not prove the image, button or Toast works on a device; that is a separate manual emulator/device check.
