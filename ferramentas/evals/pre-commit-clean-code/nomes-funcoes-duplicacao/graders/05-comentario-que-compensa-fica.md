---
type: regex
pattern: 'd = .*# days past the due date|days_\w+ = |\w+_days = '
target: { source: file, path: shop/billing/invoice.py }
weight: 1
---

