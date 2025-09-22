<script setup lang="ts">
defineProps<{
  variant?: "primary" | "secondary" | "accent";
}>();
</script>

<template>
  <button class="btn" :class="variant ? `btn-${variant}` : ''" v-bind="$attrs">
    <slot></slot>
  </button>
</template>

<style scoped>
.btn {
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
  border: none;
  white-space: nowrap;
}
.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-primary {
  background: #667eea;
  color: white;
}

.btn-primary:hover:not(:disabled) {
  background: #5a67d8;
}

.btn-secondary {
  background: #f5f5f5;
  color: #4a4a4a;
}
.btn-secondary:hover:not(:disabled) {
  background: #e5e5e5;
}

.btn-accent {
  background: #ffd60a;
  color: #1a1a1a;
}
.btn-accent:hover:not(:disabled) {
  background: #ffc800;
}
</style>
