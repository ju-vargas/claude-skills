#!/usr/bin/env bash
set -eu
src="$(cd "$(dirname "$0")" && pwd)/files"
git init -q -b main .
git config user.name "Eval"
git config user.email "eval@example.com"
cp -R "$src/base/." .
git add -A
git commit -q -m "Initial version"
cp -R "$src/work/." .
mkdir -p "$HOME/.config/pre-commit-clean-code/languages"
cp "$src/tcl.md" "$HOME/.config/pre-commit-clean-code/languages/tcl.md"
