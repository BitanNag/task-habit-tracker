<script setup lang="ts">
import { computed, onMounted } from "vue";
import { storeToRefs } from "pinia";
import { useAnalyticsStore, type AnalyticsStats } from "./stores/analyticsStore";
import StatCard from "@/components/common/StatCard.vue";
import LineChart from "./components/LineChart.vue";
import PieChart from "./components/PieChart.vue";
import HabitHeatmap from "./components/HabitHeatmap.vue"; // Import Heatmap

const analyticsStore = useAnalyticsStore();
// Destructure heatmapData from the store
const { stats, chartData, heatmapData, loading, error } = storeToRefs(analyticsStore);

const statCardMeta = {
  tasks_completed: { label: "Tasks Completed" },
  success_rate: { label: "Success Rate" },
  best_streak: { label: "Best Streak" },
  daily_average: { label: "Daily Average" },
};

const statCardsArray = computed(() => {
  if (!stats.value) return [];
  return Object.keys(stats.value).map((key) => {
    const statKey = key as keyof AnalyticsStats;
    return {
      key: statKey,
      ...stats.value![statKey],
      ...statCardMeta[statKey],
    };
  });
});

const taskCompletionChartData = computed(() => {
  if (!chartData.value) {
    return { labels: [], datasets: [] };
  }
  return {
    labels: chartData.value.task_completion_trend.labels,
    datasets: [
      {
        label: "Tasks Completed",
        backgroundColor: "#667EEA",
        borderColor: "#667EEA",
        data: chartData.value.task_completion_trend.data,
        tension: 0.2,
      },
    ],
  };
});

const categoryDistributionChartData = computed(() => {
  if (!chartData.value) {
    return { labels: [], datasets: [] };
  }
  return {
    labels: chartData.value.category_distribution.labels,
    datasets: [
      {
        backgroundColor: ["#667EEA", "#ED8936", "#4299E1", "#48BB78"],
        data: chartData.value.category_distribution.data,
      },
    ],
  };
});

onMounted(() => {
  analyticsStore.fetchAnalyticsStats();
});
</script>

<template>
  <div class="analytics-page">
    <div v-if="loading" class="loading-state">Loading Analytics...</div>
    <div v-else-if="error" class="error-state">{{ error }}</div>

    <div v-else-if="stats && chartData && heatmapData" class="content-wrapper">
      <div class="stats-grid">
        <StatCard
          v-for="card in statCardsArray"
          :key="card.key"
          :value="card.value"
          :label="card.label"
          :trend="card.trend"
          :trend-direction="card.trend_direction"
        />
      </div>

      <div class="widget">
        <div class="widget-title">
          <span>Task Completion Trend</span>
        </div>
        <div class="chart-container" style="height: 300px">
          <LineChart :chart-data="taskCompletionChartData" />
        </div>
      </div>

      <div class="bottom-grid">
        <div class="widget">
          <div class="widget-title">
            <span>Category Distribution</span>
          </div>
          <div class="chart-container" style="height: 250px">
            <PieChart :chart-data="categoryDistributionChartData" />
          </div>
        </div>

        <div class="widget">
          <div class="widget-title">
            <span>Habit Performance</span>
          </div>
          <HabitHeatmap :heatmap-data="heatmapData" />
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.analytics-page {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.loading-state,
.error-state {
  text-align: center;
  padding: 40px;
  color: #999;
}

.content-wrapper {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 24px;
}

.widget {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.widget-title {
  font-size: 16px;
  font-weight: 600;
  color: #1a1a1a;
  margin-bottom: 20px;
}

.chart-container {
  position: relative;
}

.bottom-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}

.bottom-grid > .widget {
  min-width: 0;
}

@media (max-width: 1024px) {
  .bottom-grid {
    grid-template-columns: 1fr;
  }
}
</style>
