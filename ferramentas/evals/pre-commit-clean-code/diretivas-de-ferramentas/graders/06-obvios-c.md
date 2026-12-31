---
type: regex
pattern: 'start the blink|call blink_step'
match: not_contains
target: { source: file, path: Core/Src/main.c }
weight: 1
---

