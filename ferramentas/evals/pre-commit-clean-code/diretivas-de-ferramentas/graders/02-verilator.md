---
type: regex
pattern: 'verilator public_flat_rd[\s\S]*verilator lint_off[\s\S]*verilator lint_on'
target: { source: file, path: rtl/fifo_level.sv }
weight: 1
---

