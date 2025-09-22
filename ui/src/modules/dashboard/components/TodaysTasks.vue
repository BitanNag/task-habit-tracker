<script setup lang="ts">
import { computed } from "vue";
import { storeToRefs } from "pinia";
import { useTaskStore } from "@/modules/tasks/stores/taskStore";
import { ICONS } from "@/core/icons";

const taskStore = useTaskStore();

const { tasks } = storeToRefs(taskStore);

const incompleteTasks = computed(() => {
  return tasks.value.filter((task) => !task.completed);
});
</script>

<template>
  <div class="widget">
    <div class="widget-title">
      <span>Today's Tasks</span>
      <RouterLink to="/tasks" class="widget-link">View all →</RouterLink>
    </div>

    <div class="task-list" v-if="incompleteTasks.length > 0">
      <div v-for="task in incompleteTasks" :key="task.id" class="task-item">
        <div class="task-checkbox"></div>
        <div class="task-content">
          <div class="task-title">{{ task.title }}</div>
        </div>
      </div>
    </div>
    <div v-else class="empty-state">
      <p>{{ ICONS.PARTY }}</p>
      <p>All tasks completed!</p>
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

.task-item {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 12px 0;
  border-bottom: 1px solid #f0f0f0;
}

.task-item:last-child {
  border-bottom: none;
}

.task-checkbox {
  width: 20px;
  height: 20px;
  border: 2px solid #e5e5e5;
  border-radius: 50%;
  cursor: pointer;
  transition: all 0.2s;
  flex-shrink: 0;
}

.task-checkbox:hover {
  border-color: #667eea;
}

.task-content {
  flex: 1;
}

.task-title {
  font-size: 14px;
  color: #1a1a1a;
}

.empty-state {
  text-align: center;
  padding: 20px;
  color: #999;
}
</style>
