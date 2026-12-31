---
type: regex
pattern: 'get_or_create|ensure_invoice|find_or_create|get_invoice[^\n]{0,120}(cria|insere|grava|create|insert)'
flags: i
target: last_message
weight: 1
---
