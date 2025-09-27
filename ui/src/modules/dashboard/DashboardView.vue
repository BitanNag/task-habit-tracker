<script setup lang="ts">
import { computed, onMounted } from "vue";
import { storeToRefs } from "pinia";
import { useDashboardStore, type DashboardStats } from "./stores/dashboardStore";
import StatCard from "@/components/common/StatCard.vue";
import TodaysTasks from "./components/TodaysTasks.vue";
import TodaysHabits from "./components/TodaysHabits.vue";
import TimeTracking from "./components/TimeTracking.vue";

const dashboardStore = useDashboardStore();
const { stats, loading: statsLoading } = storeToRefs(dashboardStore);

const statCardMeta = {
  tasks_today: { label: "Tasks Today" },
  completion_rate: { label: "Completion Rate" },
  day_streak: { label: "Day Streak" },
  habits_done: { label: "Habits Done" },
};

const statCardsArray = computed(() => {
  if (!stats.value) return [];
  return Object.keys(stats.value).map((key) => {
    const statKey = key as keyof DashboardStats;
    return {
      key: statKey,
      ...stats.value![statKey],
      ...statCardMeta[statKey],
    };
  });
});

onMounted(() => {
  dashboardStore.fetchDashboardStats();
});
</script>

<template>
  <div class="dashboard">
    <div v-if="!stats && statsLoading" class="loading-message">Loading stats...</div>

    <div v-if="stats" class="stats-grid" :class="{ updating: statsLoading }">
      <StatCard
        v-for="card in statCardsArray"
        :key="card.key"
        :value="card.value"
        :label="card.label"
        :trend="card.trend"
        :trend-direction="card.trend_direction"
      />
    </div>

    <div class="dashboard-grid">
      <TodaysTasks />
      <TimeTracking />
    </div>
    <TodaysHabits />
  </div>
</template>

<style scoped>
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 24px;
  margin-bottom: 24px;
  transition: opacity 0.3s ease;
}

.stats-grid.updating {
  opacity: 0.6;
}

.dashboard-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 24px;
  margin-bottom: 24px;
}

.loading-message {
  text-align: center;
  padding: 40px;
  color: #999;
}

@media (max-width: 1024px) {
  .dashboard-grid {
    grid-template-columns: 1fr;
  }
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .stats-grid {
    grid-template-columns: 1fr;
  }
}
</style>
