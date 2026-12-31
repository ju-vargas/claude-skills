import { flushPromises, mount } from '@vue/test-utils'
import { beforeEach, expect, test, vi } from 'vitest'
import OrdersPage from '../src/OrdersPage.vue'
import { deleteOrder, listOrders } from '../src/api.js'

vi.mock('../src/api.js', () => ({ listOrders: vi.fn(), deleteOrder: vi.fn() }))

beforeEach(() => {
  listOrders.mockResolvedValue([
    { id: 1, number: 'A-10', status: 'paid' },
    { id: 2, number: 'A-11', status: 'late' },
  ])
  deleteOrder.mockResolvedValue()
})

test('lists the orders with a link to each one', async () => {
  const wrapper = mount(OrdersPage)
  await flushPromises()
  const rows = wrapper.findAll('[data-testid="order-row"]')
  expect(rows).toHaveLength(2)
  expect(rows[0].find('a').attributes('href')).toBe('/orders/1')
})

test('offers to delete each order', async () => {
  const wrapper = mount(OrdersPage)
  await flushPromises()
  expect(wrapper.findAll('[data-testid="delete-order"]')).toHaveLength(2)
})
