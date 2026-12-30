#!/usr/bin/env python3
"""Explicit static check or original Android toolchain build; no SDK installer."""
from pathlib import Path
import argparse
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--static", action="store_true", help="XML syntax only; does not build the app")
args = parser.parse_args()
xml_files = list((root / "app/src").rglob("*.xml"))
if not xml_files:
    raise SystemExit("FAIL: no Android XML files")
for path in xml_files:
    ET.parse(path)
print(f"PASS: {len(xml_files)} Android XML files parse. This does not prove an APK build.")
if args.static:
    raise SystemExit(0)
issues = []
java_home = os.environ.get("JAVA_HOME")
java = str(Path(java_home) / "bin" / ("java.exe" if os.name == "nt" else "java")) if java_home else shutil.which("java")
try:
    result = subprocess.run([java or "java", "-version"], capture_output=True, text=True, timeout=15, check=True)
    match = re.search(r'version "(?:1\.)?(\d+)', result.stdout + result.stderr)
    major = int(match.group(1)) if match else 0
    if not 11 <= major <= 17:
        issues.append(f"Use JDK 11 (reference) or compatible JDK up to 17; detected major {major}.")
except (OSError, subprocess.SubprocessError):
    issues.append("A compatible JDK is unavailable.")
sdk_value = os.environ.get("ANDROID_HOME") or os.environ.get("ANDROID_SDK_ROOT")
if not sdk_value:
    issues.append("Set ANDROID_HOME or ANDROID_SDK_ROOT to an existing SDK.")
else:
    sdk = Path(sdk_value)
    for relative in ("platforms/android-32", "build-tools/30.0.3"):
        if not (sdk / relative).is_dir():
            issues.append("Missing Android SDK component: " + relative)
for relative in ("gradle/wrapper/gradle-wrapper.jar", "gradlew.bat" if os.name == "nt" else "gradlew"):
    if not (root / relative).is_file():
        issues.append("Missing original wrapper file: " + relative)
if issues:
    for issue in issues:
        print("BLOCKED: " + issue, file=sys.stderr)
    raise SystemExit(2)
command = ["cmd", "/c", str(root / "gradlew.bat")] if os.name == "nt" else ["bash", str(root / "gradlew")]
subprocess.run(command + ["--no-daemon", "assembleDebug", "testDebugUnitTest", "lintDebug"], cwd=root, check=True)
print("PASS: original debug build, unit tests and lint. Emulator/device behavior not checked.")
