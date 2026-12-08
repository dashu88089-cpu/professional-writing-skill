#!/usr/bin/env bash
set -euo pipefail

SCOPE="${1:-user}"
SOURCE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

case "$SCOPE" in
  user) TARGET_ROOT="$HOME/.agents/skills" ;;
  project) TARGET_ROOT="$PWD/.agents/skills" ;;
  *)
    echo "Usage: $0 [user|project]"
    exit 1
    ;;
esac

TARGET="$TARGET_ROOT/professional-writing"
mkdir -p "$TARGET_ROOT"
if [[ -e "$TARGET" ]]; then
  echo "Existing installation found: $TARGET"
  echo "Back it up or remove it before reinstalling."
  exit 2
fi
cp -R "$SOURCE" "$TARGET"
echo "Installed Professional Writing Skill to: $TARGET"
echo "Reload Codex and test the skill."
