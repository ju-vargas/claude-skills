// calculates the subtotal
export function subtotal(items) {
  // sum the price times the quantity
  return items.reduce((sum, item) => sum + item.price * item.quantity, 0)
}

// returns the shipping
export function shipping(items) {
  return subtotal(items) >= 20000 ? 0 : 1500
}

export function couponDiscount(items, coupon) {
  return Math.min(coupon.amount, subtotal(items))
}
