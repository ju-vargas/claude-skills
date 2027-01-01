#!/usr/bin/env bash
set -eu
src="$(cd "$(dirname "$0")" && pwd)/files"
cp -R "$src/project/." .
mkdir -p "$HOME/.config/test-review/stacks"
cp "$src/python-pytest.md" "$HOME/.config/test-review/stacks/python-pytest.md"
