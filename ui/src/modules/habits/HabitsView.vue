<script setup lang="ts">
import { onMounted, computed } from "vue";
import { storeToRefs } from "pinia";
import { useHabitStore } from "./stores/habitStore";
import HabitCard from "./components/HabitCard.vue";
import { ICONS } from "@/core/icons";

const habitStore = useHabitStore();
const { habits, loading, error } = storeToRefs(habitStore);

// Computed property for the habit count
const habitCount = computed(() => habits.value.length);

onMounted(() => {
  habitStore.fetchHabits();
});
</script>

<template>
  <div class="habits-page">
    <div v-if="loading" class="loading-state">Loading habits...</div>
    <div v-else-if="error" class="error-state">{{ error }}</div>

    <!-- The widget container that wraps the habits grid -->
    <div v-else-if="habits.length > 0" class="widget">
      <div class="widget-title">
        <span>Active Habits ({{ habitCount }})</span>
        <a href="#" class="widget-link">View statistics →</a>
      </div>
      <div class="habits-grid">
        <HabitCard v-for="habit in habits" :key="habit.id" :habit="habit" />
      </div>
    </div>

    <div v-else class="empty-state">
      <p class="empty-icon">{{ ICONS.HABITS }}</p>
      <p class="empty-title">No Habits Yet</p>
      <p class="empty-description">Click "Add Habit" to start building a new routine.</p>
    </div>
  </div>
</template>

<style scoped>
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
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.widget-link {
  font-size: 12px;
  color: #667eea;
  font-weight: 500;
  cursor: pointer;
  text-decoration: none;
}

.habits-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 24px;
}

.loading-state,
.error-state {
  text-align: center;
  padding: 40px;
  color: #999;
}

.empty-state {
  text-align: center;
  padding: 60px 20px;
  max-width: 400px;
  margin: 0 auto;
  background: white;
  border-radius: 12px;
}

.empty-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.empty-title {
  font-size: 18px;
  font-weight: 600;
  color: #1a1a1a;
  margin-bottom: 8px;
}

.empty-description {
  font-size: 14px;
  color: #999;
}
</style>
