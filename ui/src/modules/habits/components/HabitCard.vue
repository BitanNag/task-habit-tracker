<script setup lang="ts">
import { computed } from "vue";
import { storeToRefs } from "pinia";
import { useHabitStore, type Habit } from "../stores/habitStore";
import { useUiStore } from "@/stores/uiStore";
import { ICONS } from "@/core/icons";

const props = defineProps<{ habit: Habit }>();

const habitStore = useHabitStore();
const uiStore = useUiStore();
const { isCompletedToday } = habitStore;
const { habitChoices } = storeToRefs(habitStore);

const handleDelete = () => {
  // We use window.confirm for simplicity, but a custom modal could be used here.
  if (window.confirm(`Are you sure you want to delete the habit "${props.habit.title}"?`)) {
    habitStore.deleteHabit(props.habit.id);
  }
};

const weeklyProgress = computed(() => {
  const lastSevenDays = Array.from({ length: 7 }, (_, i) => {
    const d = new Date();
    d.setDate(d.getDate() - (6 - i));
    return d;
  });
  const habitLogs = new Set(props.habit.logs.map((log) => log.completion_date));
  const todayString = new Date().toISOString().split("T")[0]!;

  return lastSevenDays.map((date) => {
    const dateString = date.toISOString().split("T")[0]!;
    return {
      date: date,
      dayInitial: date.toLocaleDateString("en-US", { weekday: "short" }).charAt(0),
      isCompleted: habitLogs.has(dateString),
      isToday: dateString === todayString,
    };
  });
});
</script>

<template>
  <div class="habit-card">
    <div class="habit-icon">
      {{ habitChoices ? habitChoices.icons[habit.icon] : ICONS.HABITS }}
    </div>

    <div class="habit-name">{{ habit.title }}</div>
    <div class="habit-streak">0</div>
    <div class="habit-label">Day Streak</div>

    <div class="week-progress">
      <div class="week-progress-label">This Week</div>
      <div class="week-progress-days">
        <div
          v-for="(day, index) in weeklyProgress"
          :key="index"
          class="week-day"
          :class="{ completed: day.isCompleted, today: day.isToday }"
          :title="day.date.toLocaleDateString()"
        >
          {{ day.dayInitial }}
        </div>
      </div>
    </div>

    <button
      class="habit-check-btn"
      :class="{ completed: isCompletedToday(habit.id) }"
      @click="habitStore.toggleHabitCompletionForToday(habit.id)"
    >
      {{ isCompletedToday(habit.id) ? "✓ Done" : "Mark Done" }}
    </button>

    <!-- New container for Edit and Delete buttons -->
    <div class="card-footer-actions">
      <button class="footer-action-btn" @click="uiStore.openHabitModal(habit)">
        <span class="action-icon">{{ ICONS.EDIT }}</span> Edit
      </button>
      <button class="footer-action-btn delete" @click="handleDelete">
        <span class="action-icon">{{ ICONS.DELETE }}</span> Delete
      </button>
    </div>
  </div>
</template>

<style scoped>
.habit-card {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  text-align: center;
  transition: all 0.2s;
  display: flex;
  flex-direction: column;
  align-items: center; /* This will center the icon, name, streak, and label */
}

.habit-icon {
  font-size: 32px;
  margin-bottom: 12px;
}

.habit-name {
  font-size: 14px;
  font-weight: 600;
  color: #1a1a1a;
  margin-bottom: 8px;
  min-height: 3em;
}

.habit-streak {
  font-size: 20px;
  font-weight: 700;
  color: #667eea;
  margin-bottom: 4px;
}

.habit-label {
  font-size: 11px;
  color: #999;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.week-progress {
  margin: 16px 0;
  padding: 12px;
  background: #f5f5f5;
  border-radius: 8px;
  width: 100%; /* Make this full-width */
}

.week-progress-label {
  font-size: 12px;
  color: #999;
  margin-bottom: 8px;
}

.week-progress-days {
  display: flex;
  gap: 4px;
  justify-content: center;
}

.week-day {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: #e5e5e5;
  color: #999;
  font-size: 12px;
  font-weight: 500;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}

.week-day.today {
  outline: 2px solid #667eea;
}

.week-day.completed {
  background: #22c55e;
  color: white;
}

.habit-check-btn {
  margin-top: auto;
  padding: 8px 12px;
  background: #f0f0f0;
  border: none;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
  width: 100%; /* Make this full-width */
}

.habit-check-btn:hover:not(.completed) {
  background: #667eea;
  color: white;
}

.habit-check-btn.completed {
  background: #22c55e;
  color: white;
}

/* New Styles for the footer buttons */
.card-footer-actions {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px solid #f0f0f0;
  width: 100%; /* Make this full-width */
}

.footer-action-btn {
  flex: 1;
  background: none;
  border: none;
  color: #999;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  padding: 8px;
  border-radius: 6px;
  transition:
    background-color 0.2s,
    color 0.2s;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
}

.footer-action-btn:hover {
  background-color: #f5f5f5;
  color: #333;
}

.footer-action-btn.delete:hover {
  background-color: #fee2e2;
  color: #ef4444;
}

.action-icon {
  font-size: 14px;
}
</style>
