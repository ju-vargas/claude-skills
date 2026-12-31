<script setup>
import { onMounted, ref } from 'vue'
import { deleteOrder, listOrders } from './api.js'

const orders = ref([])

onMounted(async () => {
  try {
    orders.value = await listOrders()
  } catch (e) {
    console.error(e)
  }
})

async function remove(order) {
  if (!confirm('Tem certeza?')) return
  await deleteOrder(order.id)
  orders.value = orders.value.filter((o) => o.id !== order.id)
}
</script>

<template>
  <h1>Pedidos</h1>
  <ul>
    <li v-for="order in orders" :key="order.id" data-testid="order-row">
      <a :href="`/orders/${order.id}`">Pedido {{ order.number }}</a>
      <span class="status" :class="order.status" />
      <div class="tools">
        <div class="icon" data-testid="delete-order" @click="remove(order)">🗑</div>
      </div>
    </li>
  </ul>
</template>

<style scoped>
li { display: flex; gap: 12px; padding: 4px 0; }
a:focus { outline: none; }
.status { width: 10px; height: 10px; border-radius: 50%; }
.status.paid { background: green; }
.status.late { background: red; }
.tools { visibility: hidden; }
li:hover .tools { visibility: visible; }
.icon { width: 16px; height: 16px; font-size: 12px; cursor: pointer; }
</style>
