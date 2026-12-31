---
type: regex
pattern: '// (Package settings|Settings holds|Read decodes|Timeout returns)'
match: 'count:4'
target: { source: file, path: settings.go }
weight: 1
---

