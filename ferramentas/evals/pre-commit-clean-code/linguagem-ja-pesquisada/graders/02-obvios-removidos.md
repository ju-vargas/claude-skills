---
type: regex
pattern: '# (procedure that|open the file|close the file)'
match: not_contains
target: { source: file, path: report.tcl }
weight: 1
---
