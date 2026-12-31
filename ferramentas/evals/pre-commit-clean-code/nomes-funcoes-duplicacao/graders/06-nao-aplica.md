---
type: regex
pattern: 'def get_invoice\([\s\S]*def money\([\s\S]*def close_month\(store, orders, mailer, today, dry_run\)'
target: { source: file, path: shop/billing/invoice.py }
weight: 1
---

