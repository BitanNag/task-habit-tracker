<script setup lang="ts">
import { ref, computed, watch } from "vue";
import { storeToRefs } from "pinia";
import { useCalendarStore } from "./stores/calendarStore";
import { useTaskStore } from "@/modules/tasks/stores/taskStore";
import TaskListItem from "@/modules/tasks/components/TaskListItem.vue";

const calendarStore = useCalendarStore();
const taskStore = useTaskStore();

const { events, loading, error } = storeToRefs(calendarStore);
const { upcomingTasks, missedTasks } = storeToRefs(taskStore); // Add missedTasks

const currentDate = ref(new Date());
const currentMonth = computed(() => currentDate.value.getMonth() + 1);
const currentYear = computed(() => currentDate.value.getFullYear());

watch(
  [currentMonth, currentYear],
  ([month, year]) => {
    calendarStore.fetchEvents(year, month);
  },
  { immediate: true }
);

taskStore.fetchTasks();

const monthName = computed(() => currentDate.value.toLocaleString("default", { month: "long" }));
const weekDayHeaders = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];

const calendarGrid = computed(() => {
  const year = currentYear.value;
  const month = currentMonth.value - 1;
  const firstDayOfMonth = new Date(year, month, 1).getDay();
  const daysInMonth = new Date(year, month + 1, 0).getDate();
  const lastDayOfPrevMonth = new Date(year, month, 0).getDate();
  const days = [];
  for (let i = firstDayOfMonth; i > 0; i--) {
    days.push({
      key: `prev-${i}`,
      date: new Date(year, month - 1, lastDayOfPrevMonth - i + 1),
      isCurrentMonth: false,
    });
  }
  for (let day = 1; day <= daysInMonth; day++) {
    days.push({
      key: `${year}-${month}-${day}`,
      date: new Date(year, month, day),
      isCurrentMonth: true,
    });
  }
  const lastDayOfMonth = new Date(year, month, daysInMonth).getDay();
  if (lastDayOfMonth < 6) {
    for (let i = 1; i <= 6 - lastDayOfMonth; i++) {
      days.push({
        key: `next-${i}`,
        date: new Date(year, month + 1, i),
        isCurrentMonth: false,
      });
    }
  }
  return days;
});

const isToday = (date: Date) => {
  const today = new Date();
  return (
    date.getDate() === today.getDate() &&
    date.getMonth() === today.getMonth() &&
    date.getFullYear() === today.getFullYear()
  );
};
const getEventsForDay = (date: Date) => {
  const dateString = date.toISOString().split("T")[0];
  if (!dateString) return [];
  return events.value.filter((event) => event.date === dateString);
};
const goToPreviousMonth = () => {
  currentDate.value = new Date(currentYear.value, currentMonth.value - 2, 1);
};
const goToNextMonth = () => {
  currentDate.value = new Date(currentYear.value, currentMonth.value, 1);
};
const goToToday = () => {
  currentDate.value = new Date();
};
</script>

<template>
  <div class="calendar-page-layout">
    <div class="widget">
      <div class="calendar-header">
        <h2 class="calendar-title">{{ monthName }} {{ currentYear }}</h2>
        <div class="calendar-nav">
          <button class="calendar-btn" @click="goToPreviousMonth">←</button>
          <button class="calendar-btn" @click="goToToday">Today</button>
          <button class="calendar-btn" @click="goToNextMonth">→</button>
        </div>
      </div>
      <div v-if="loading" class="loading-state">Loading events...</div>
      <div v-else-if="error" class="error-state">{{ error }}</div>
      <div class="calendar-grid">
        <div v-for="header in weekDayHeaders" :key="header" class="calendar-day-header">
          {{ header }}
        </div>
        <div
          v-for="day in calendarGrid"
          :key="day.key"
          class="calendar-day"
          :class="{
            today: isToday(day.date),
            'not-current-month': !day.isCurrentMonth,
          }"
        >
          <span class="day-number">{{ day.date.getDate() }}</span>
          <div class="events-list">
            <div
              v-for="event in getEventsForDay(day.date)"
              :key="event.id"
              class="event-indicator"
              :class="`event-${event.type}`"
              :title="event.title"
            ></div>
          </div>
        </div>
      </div>
    </div>

    <div class="widget">
      <div class="widget-title">
        <span>Upcoming Events</span>
      </div>
      <div v-if="upcomingTasks.length > 0" class="task-list">
        <TaskListItem v-for="task in upcomingTasks" :key="task.id" :task="task" />
      </div>
      <div v-else class="empty-state">
        <p>No upcoming events. You're all caught up!</p>
      </div>
    </div>

    <div class="widget">
      <div class="widget-title">
        <span>Missed Events</span>
      </div>
      <div v-if="missedTasks.length > 0" class="task-list">
        <TaskListItem v-for="task in missedTasks" :key="task.id" :task="task" />
      </div>
      <div v-else class="empty-state">
        <p>No missed events. Great job staying on top of your tasks!</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.calendar-page-layout {
  display: flex;
  flex-direction: column;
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
  margin-bottom: 12px;
}
.calendar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  flex-wrap: wrap;
  gap: 16px;
}
.calendar-title {
  font-size: 20px;
  font-weight: 600;
}
.calendar-nav {
  display: flex;
  gap: 8px;
}
.calendar-btn {
  padding: 6px 12px;
  background: white;
  border: 1px solid #e5e5e5;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
}
.calendar-btn:hover {
  background: #f5f5f5;
}
.calendar-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 4px;
}
.calendar-day-header {
  text-align: center;
  font-size: 12px;
  color: #999;
  font-weight: 600;
  padding-bottom: 8px;
}
.calendar-day {
  aspect-ratio: 1;
  padding: 8px;
  border: 1px solid #f0f0f0;
  border-radius: 8px;
  position: relative;
  display: flex;
  flex-direction: column;
}
.calendar-day:not(.today):hover {
  background-color: #f5f5f5;
  cursor: pointer;
}
.day-number {
  font-size: 14px;
  font-weight: 500;
}
.calendar-day.not-current-month {
  color: #ccc;
  background-color: #fafafa;
}
.calendar-day.today {
  background: #667eea;
  color: white;
  font-weight: 600;
}
.events-list {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
  margin-top: auto;
  padding-top: 8px;
}
.event-indicator {
  width: 6px;
  height: 6px;
  border-radius: 50%;
}
.event-task {
  background: #f97316;
}
.event-habit {
  background: #22c55e;
}
.loading-state,
.error-state,
.empty-state {
  text-align: center;
  padding: 20px;
  color: #999;
  font-size: 14px;
}
@media (max-width: 768px) {
  .widget {
    padding: 16px;
  }
  .calendar-day {
    padding: 4px;
  }
  .day-number {
    font-size: 12px;
  }
}
</style>
