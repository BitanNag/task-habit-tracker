<script setup lang="ts">
defineProps<{
  value: string | number;
  label: string;
  trend: string;
  trendDirection: "up" | "down" | "neutral";
}>();
</script>

<template>
  <div class="stat-card">
    <div class="stat-content">
      <div class="stat-value">{{ value }}</div>
      <div class="stat-label">{{ label }}</div>
      <div v-if="trend" class="stat-trend" :class="`trend-${trendDirection}`">
        {{ trend }}
      </div>
    </div>
  </div>
</template>

<style scoped>
.stat-card {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}
.stat-value {
  font-size: 28px;
  font-weight: 700;
  color: #1a1a1a;
}
.stat-label {
  font-size: 12px;
  color: #999;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}
.stat-trend {
  font-size: 12px;
  margin-top: 8px;
  font-weight: 500;
}
.trend-up {
  color: #22c55e; /* Green */
}
.trend-down {
  color: #ef4444; /* Red */
}
.trend-neutral {
  color: #999; /* Gray */
}
</style>
