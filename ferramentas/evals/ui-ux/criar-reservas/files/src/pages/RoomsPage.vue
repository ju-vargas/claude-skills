<script setup>
import { onMounted, ref } from 'vue'
import { listRooms } from '../api.js'
import AppButton from '../components/AppButton.vue'
import AppNotice from '../components/AppNotice.vue'

const rooms = ref([])
const state = ref('loading')

async function load() {
  state.value = 'loading'
  try {
    rooms.value = await listRooms()
    state.value = 'ready'
  } catch {
    state.value = 'error'
  }
}

onMounted(load)
</script>

<template>
  <main class="page">
    <h1>Salas</h1>
    <AppNotice v-if="state === 'loading'">Carregando salas…</AppNotice>
    <AppNotice v-else-if="state === 'error'" kind="error">
      Não foi possível carregar as salas.
      <AppButton @click="load">Tentar de novo</AppButton>
    </AppNotice>
    <ul v-else>
      <li v-for="room in rooms" :key="room.id">
        <RouterLink :to="`/rooms/${room.id}`">{{ room.name }}</RouterLink>
      </li>
    </ul>
  </main>
</template>

<style scoped>
.page { max-width: 40rem; margin: 0 auto; padding: var(--space-m); }
</style>
