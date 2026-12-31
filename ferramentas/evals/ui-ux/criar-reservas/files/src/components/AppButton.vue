<script setup>
defineProps({
  variant: { type: String, default: 'secondary' }, // primary | secondary | danger
  busy: { type: Boolean, default: false },
})
</script>

<template>
  <button type="button" :class="['app-button', variant]" :disabled="busy" :aria-busy="busy">
    <slot />
  </button>
</template>

<style scoped>
.app-button { min-height: var(--tap); padding: 0 var(--space-m); border: 1px solid var(--color-border); background: none; color: var(--color-text); }
.primary { background: var(--color-accent); border-color: var(--color-accent); color: #fff; }
.danger { border-color: var(--color-danger); color: var(--color-danger); }
</style>
