<script setup lang="ts">
import { computed } from "vue";

interface HeatmapData {
  habit_id: number;
  title: string;
  completion_dates: string[];
}

const props = defineProps<{
  heatmapData: HeatmapData[];
}>();

// Generate the list of the last 30 days to serve as columns
const dateColumns = computed(() => {
  return Array.from({ length: 30 }, (_, i) => {
    const d = new Date();
    d.setDate(d.getDate() - (29 - i));
    return d;
  });
});

// Create a more efficient data structure for checking completions
const completionsByHabit = computed(() => {
  const map = new Map<number, Set<string>>();
  for (const habit of props.heatmapData) {
    map.set(habit.habit_id, new Set(habit.completion_dates));
  }
  return map;
});

// Function to check if a habit was completed on a specific date
const isCompleted = (habitId: number, date: Date): boolean => {
  const dateString = date.toISOString().split("T")[0];
  if (!dateString) return false;
  return completionsByHabit.value.get(habitId)?.has(dateString) ?? false;
};
</script>

<template>
  <div class="heatmap-container">
    <div class="header-cell habit-title-header">Habit</div>

    <div v-for="date in dateColumns" :key="date.toISOString()" class="header-cell date-header">
      <span class="month">{{ date.toLocaleDateString("en-US", { month: "short" }) }}</span>
      <span class="day">{{ date.getDate() }}</span>
    </div>

    <template v-for="habit in heatmapData" :key="habit.habit_id">
      <div class="cell habit-title-cell">{{ habit.title }}</div>
      <div
        v-for="date in dateColumns"
        :key="date.toISOString()"
        class="cell data-cell"
        :class="{ completed: isCompleted(habit.habit_id, date) }"
        :title="`${habit.title} - ${date.toLocaleDateString()}`"
      ></div>
    </template>
  </div>
</template>

<style scoped>
.heatmap-container {
  display: grid;
  grid-template-columns: 200px repeat(30, 30px);
  gap: 4px;
  overflow-x: auto;
  padding: 4px;
  padding-bottom: 16px;
}

.heatmap-container::-webkit-scrollbar {
  height: 8px;
}

.heatmap-container::-webkit-scrollbar-track {
  background: transparent;
}

.heatmap-container::-webkit-scrollbar-thumb {
  background-color: #d1d5db;
  border-radius: 4px;
}

/* Firefox */
.heatmap-container {
  scrollbar-width: thin;
  scrollbar-color: #d1d5db transparent;
}

.header-cell,
.cell {
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 4px;
}

.header-cell {
  font-size: 11px;
  color: #999;
  position: sticky;
  top: 0;
  background: white;
  z-index: 1;
}

.date-header {
  flex-direction: column;
}

.month {
  font-size: 10px;
}

.day {
  font-weight: 600;
}

.habit-title-header,
.habit-title-cell {
  justify-content: flex-start;
  font-size: 13px;
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  padding: 0 8px;
  position: sticky;
  left: -5px;
  background: white;
  z-index: 2;
}

.habit-title-header {
  z-index: 3;
}

.data-cell {
  width: 30px;
  height: 30px;
  background-color: #ebedf0;
  border: 1px solid rgba(27, 31, 35, 0.06);
}

.data-cell.completed {
  background-color: #22c55e;
}
</style>
