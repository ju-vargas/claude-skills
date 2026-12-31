<script setup>
defineProps({ kind: { type: String, default: 'info' } }) // info | error | success
</script>

<template>
  <div :class="['app-notice', kind]" :role="kind === 'error' ? 'alert' : 'status'"><slot /></div>
</template>

<style scoped>
.app-notice { padding: var(--space-m); border-left: 4px solid var(--color-border); }
.error { border-color: var(--color-danger); }
</style>
