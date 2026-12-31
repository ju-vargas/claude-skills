---
type: regex
pattern: '#.*connection.*worker|#.*worker.*connection'
flags: i
target: { source: file, path: worker.py }
weight: 1
---

