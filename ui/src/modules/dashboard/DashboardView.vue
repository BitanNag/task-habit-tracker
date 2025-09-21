<script setup lang="ts">
import StatCard from "./components/StatCard.vue";
import TodaysTasks from "./components/TodaysTasks.vue";
import { ICONS } from "@/core/icons";
</script>

<template>
  <div class="dashboard">
    <div class="stats-grid">
      <StatCard :value="12" label="Tasks Today" :icon="ICONS.TASKS" />
      <StatCard :value="'75%'" label="Completion Rate" :icon="ICONS.COMPLETION" />
      <StatCard :value="7" label="Day Streak" :icon="ICONS.STREAK" />
      <StatCard :value="'4 / 5'" label="Habits Done" :icon="ICONS.HABITS" />
    </div>

    <div class="dashboard-grid">
      <TodaysTasks />
    </div>
  </div>
</template>

<style scoped>
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 24px;
  margin-bottom: 24px;
}

.dashboard-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 24px;
}
</style>
