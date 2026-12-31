---
type: regex
pattern: 'export function couponDiscount\(items, coupon\) \{\n  return Math\.min\(coupon\.amount, subtotal\(items\)\)'
target: { source: file, path: cart.js }
weight: 1
---

