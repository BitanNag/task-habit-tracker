<script setup lang="ts">
import { onMounted, computed } from "vue";
import { storeToRefs } from "pinia";
import { useTimeLogStore } from "../stores/timelogStore";
import { useTaskStore } from "@/modules/tasks/stores/taskStore";
import { ICONS } from "@/core/icons";

const timeLogStore = useTimeLogStore();
const taskStore = useTaskStore();

const { timeLogs, loading, error } = storeToRefs(timeLogStore);
const { tasks } = storeToRefs(taskStore);

const trackedTasks = computed(() => {
  return timeLogs.value.map((log) => {
    const task = tasks.value.find((t) => t.id === log.task);
    return {
      ...log,
      title: task ? task.title : "Unknown Task",
    };
  });
});

onMounted(() => {
  timeLogStore.fetchTimeLogs();
  taskStore.fetchTasks();
});
</script>

<template>
  <div class="widget">
    <div class="widget-title">
      <span>Time Tracking</span>
      <RouterLink to="/tasks" class="widget-link">See details →</RouterLink>
    </div>
    <div v-if="loading">Loading...</div>
    <div v-else-if="error">{{ error }}</div>
    <div v-else-if="trackedTasks.length > 0">
      <div v-for="log in trackedTasks" :key="log.id" class="time-tracking-item">
        <div class="time-icon">{{ ICONS.NOTE }}</div>
        <div class="time-content">
          <div class="time-title">{{ log.title }}</div>
          <div class="time-duration">{{ log.duration }}</div>
        </div>
        <div class="time-action">
          <button class="play-btn">▶</button>
        </div>
      </div>
    </div>
    <div v-else class="empty-state">
      <p>No time tracked yet.</p>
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
.time-tracking-item {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 12px 0;
  border-bottom: 1px solid #f0f0f0;
}
.time-tracking-item:last-child {
  border-bottom: none;
}
.time-icon {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  background: #f0f0f0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  flex-shrink: 0;
}
.time-content {
  flex: 1;
}
.time-title {
  font-size: 14px;
  font-weight: 500;
  color: #1a1a1a;
  margin-bottom: 4px;
}
.time-duration {
  font-size: 12px;
  color: #999;
}
.play-btn {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: #22c55e;
  color: white;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}
.play-btn:hover {
  background: #16a34a;
}
.empty-state {
  text-align: center;
  padding: 20px;
  color: #999;
}
</style>
