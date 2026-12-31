---
type: regex
pattern: 'register that holds|sequential block|assign the output'
match: not_contains
target: { source: file, path: rtl/fifo_level.sv }
weight: 1
---

