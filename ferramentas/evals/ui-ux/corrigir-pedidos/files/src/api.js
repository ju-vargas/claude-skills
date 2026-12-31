export async function listOrders() {
  const response = await fetch('/api/orders')
  if (!response.ok) throw new Error(`HTTP ${response.status}`)
  return response.json()
}

export async function deleteOrder(id) {
  const response = await fetch(`/api/orders/${id}`, { method: 'DELETE' })
  if (!response.ok) throw new Error(`HTTP ${response.status}`)
}
