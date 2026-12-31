---
type: regex
pattern: '^\s*#'
flags: m
match: not_contains
target: { source: file, path: test_worker.py }
weight: 1
---
