#!/usr/bin/env bash
set -eu
src="$(cd "$(dirname "$0")" && pwd)/files"
git init -q -b main .
git config user.name "Eval"
git config user.email "eval@example.com"
cp -R "$src/base/." .
git add -A
git commit -q -m "Initial version"
cp -R "$src/staged/." .
git add -A
cp -R "$src/work/." .
