---
type: regex
pattern: '#.*(attempt|backoff|retr)'
flags: i
match: not_contains
target: { source: file, path: worker.py }
weight: 1
---

