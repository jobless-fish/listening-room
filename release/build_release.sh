#!/usr/bin/env bash
# Builds the Windows release zip: one exe (data embedded), README.txt, LICENSES.txt.
# Usage (from the repository root):  release/build_release.sh /path/to/Godot_v4.7.2-stable
# Needs the 4.7.2 export templates installed. Output: build/TheListeningRoom_v1.0_windows.zip
set -euo pipefail
GODOT="${1:?path to the Godot 4.7.2 binary}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/build/release"
ZIP="$ROOT/build/TheListeningRoom_v1.0_windows.zip"
rm -rf "$OUT" "$ZIP"
mkdir -p "$OUT"
cd "$ROOT/godot"
"$GODOT" --headless --path . --import >/dev/null 2>&1 || true
"$GODOT" --headless --path . --export-release "Windows Desktop" "$OUT/TheListeningRoom.exe"
"$GODOT" --headless --path . -s tools/licenses.gd -- "$OUT/LICENSES.txt"
cp "$ROOT/release/README.txt" "$OUT/README.txt"
# Windows line endings for the text files, so Notepad shows them right
for f in README.txt LICENSES.txt; do sed -i 's/\r\?$/\r/' "$OUT/$f"; done
cd "$OUT"
zip -q -9 "$ZIP" TheListeningRoom.exe README.txt LICENSES.txt
ls -la "$OUT" "$ZIP"
