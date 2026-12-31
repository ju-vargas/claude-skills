---
type: regex
pattern: 'data-testid="order-row"[\s\S]*data-testid="delete-order"'
target: { source: file, path: src/OrdersPage.vue }
weight: 1
---
