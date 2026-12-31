---
type: regex
pattern: 'store\.save\(connection, job\.id, run_with_retry\(job\)\)\s+queue\.notify\(job\.id\)'
target: { source: file, path: worker.py }
weight: 1
---
