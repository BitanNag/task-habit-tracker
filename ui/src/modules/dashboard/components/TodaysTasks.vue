<script setup lang="ts">
import { onMounted } from "vue";
import { RouterLink } from "vue-router";
import { storeToRefs } from "pinia";
import { useTaskStore } from "@/modules/tasks/stores/taskStore";
import { ICONS } from "@/core/icons";
import TaskListItem from "@/modules/tasks/components/TaskListItem.vue";

const taskStore = useTaskStore();

const { todaysIncompleteTasks } = storeToRefs(taskStore);

onMounted(() => {
  taskStore.fetchTasks();
});
</script>

<template>
  <div class="widget">
    <div class="widget-title">
      <span>Today's Tasks</span>
      <RouterLink to="/tasks" class="widget-link">View all →</RouterLink>
    </div>

    <div v-if="todaysIncompleteTasks.length > 0" class="task-list">
      <TaskListItem v-for="task in todaysIncompleteTasks" :key="task.id" :task="task" />
    </div>
    <div v-else class="empty-state">
      <p class="empty-icon">{{ ICONS.PARTY }}</p>
      <p>All tasks for today complete!</p>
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

.empty-state {
  text-align: center;
  padding: 20px;
  color: #999;
}

.empty-icon {
  font-size: 24px;
  margin-bottom: 8px;
}
</style>
