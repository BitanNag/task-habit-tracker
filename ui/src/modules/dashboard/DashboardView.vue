<script setup lang="ts">
import { onMounted, computed } from "vue";
import { storeToRefs } from "pinia";
import { useDashboardStore, type DashboardStats } from "@/stores/dashboardStore"; // Import the new store
import StatCard from "./components/StatCard.vue";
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
    <div v-if="statsLoading">Loading stats...</div>
    <div v-else-if="stats" class="stats-grid">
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
}

.dashboard-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 24px;
  margin-bottom: 24px;
}
@media (max-width: 1024px) {
  .dashboard-grid {
    grid-template-columns: 1fr; /* Switch to a single column */
  }

  .stats-grid {
    grid-template-columns: repeat(2, 1fr); /* 2 columns for stat cards */
  }
}

@media (max-width: 768px) {
  .stats-grid {
    grid-template-columns: 1fr; /* 1 column for stat cards on smallest screens */
  }
}
</style>
