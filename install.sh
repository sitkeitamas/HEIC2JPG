#!/bin/bash
set -euo pipefail

APP_NAME="HEIC2JPG.app"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SOURCE_APP="$SCRIPT_DIR/$APP_NAME"
TARGET_DIR="$HOME/Applications"
TARGET_APP="$TARGET_DIR/$APP_NAME"

if [[ ! -d "$SOURCE_APP" ]]; then
	echo "Nem található: $SOURCE_APP" >&2
	exit 1
fi

mkdir -p "$TARGET_DIR"
rm -rf "$TARGET_APP"
cp -R "$SOURCE_APP" "$TARGET_APP"

echo "Telepítve: $TARGET_APP"
echo "Megnyithatod a Launchpadből vagy az Alkalmazások mappából."
