---
type: regex
pattern: 'was 20|used to|2025-03-02|deadlocked'
match: not_contains
target: { source: file, path: worker.py }
weight: 1
---

