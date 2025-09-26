<script setup lang="ts">
import { onMounted } from "vue";
import { storeToRefs } from "pinia";
import { useHabitStore } from "@/modules/habits/stores/habitStore";
import { ICONS } from "@/core/icons";

const habitStore = useHabitStore();
const { habits, loading, error, isCompletedToday, habitChoices } = storeToRefs(habitStore);

onMounted(() => {
  habitStore.fetchHabits();
  habitStore.fetchHabitChoices();
});
</script>

<template>
  <div class="widget">
    <div class="widget-title">
      <span>Today's Habits</span>
      <RouterLink to="/habits" class="widget-link">Manage habits →</RouterLink>
    </div>
    <div v-if="loading">Loading...</div>
    <div v-else-if="error">{{ error }}</div>
    <div v-else-if="habits.length > 0" class="habits-grid">
      <div v-for="habit in habits" :key="habit.id" class="habit-card">
        <div class="habit-icon">
          {{ habitChoices ? habitChoices.icons[habit.icon] : ICONS.HABITS }}
        </div>
        <div class="habit-name">{{ habit.title }}</div>
        <button
          class="habit-check-btn"
          :class="{ completed: isCompletedToday(habit.id) }"
          @click="habitStore.toggleHabitCompletionForToday(habit.id)"
        >
          {{ isCompletedToday(habit.id) ? "✓ Done" : "Mark Done" }}
        </button>
      </div>
    </div>
    <div v-else class="empty-state">
      <p>No habits yet. Go add one!</p>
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
  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  gap: 16px;
}
.habit-card {
  background: #fafafa;
  border: 1px solid #f0f0f0;
  border-radius: 12px;
  padding: 20px;
  text-align: center;
  transition: all 0.2s;
}
.habit-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}
.habit-icon {
  font-size: 32px;
  margin-bottom: 12px;
}
.habit-name {
  font-size: 14px;
  font-weight: 600;
  color: #1a1a1a;
  margin-bottom: 12px;
}
.habit-check-btn {
  padding: 6px 12px;
  background: #f0f0f0;
  border: none;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
  width: 100%;
}
.habit-check-btn:hover {
  background: #667eea;
  color: white;
}
.habit-check-btn.completed {
  background: #22c55e;
  color: white;
}
.empty-state {
  text-align: center;
  padding: 20px;
  color: #999;
}
</style>
