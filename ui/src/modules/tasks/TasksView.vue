<script setup lang="ts">
import { computed, onMounted } from "vue";
import { storeToRefs } from "pinia";
import { useTaskStore } from "./stores/taskStore";
import TaskListItem from "./components/TaskListItem.vue";
import { ICONS } from "@/core/icons";

const taskStore = useTaskStore();

const { loading, error, statusFilter, categoryFilter, filteredTasks } = storeToRefs(taskStore);

onMounted(() => {
  taskStore.fetchTasks();
});

const areFiltersActive = computed(() => {
  return statusFilter.value !== "All" || categoryFilter.value !== "All";
});
</script>

<template>
  <div class="tasks-page">
    <div class="widget">
      <div class="widget-title">
        <span v-if="areFiltersActive">Filtered Tasks ({{ filteredTasks.length }})</span>
        <span v-else>All Tasks ({{ filteredTasks.length }})</span>
        <div class="filter-controls">
          <select v-model="statusFilter" class="filter-select">
            <option>All</option>
            <option>Active</option>
            <option>Completed</option>
          </select>
          <select v-model="categoryFilter" class="filter-select">
            <option>All</option>
            <option>Work</option>
            <option>Personal</option>
            <option>Health</option>
            <option>Learning</option>
          </select>
        </div>
      </div>

      <div v-if="loading" class="loading-state">Loading tasks...</div>
      <div v-else-if="error" class="error-state">{{ error }}</div>
      <div v-else-if="filteredTasks.length > 0" class="task-list">
        <TaskListItem v-for="task in filteredTasks" :key="task.id" :task="task" />
      </div>
      <div v-else class="empty-state">
        <p class="empty-icon">{{ ICONS.SEARCH }}</p>
        <p class="empty-title">No tasks match your filters!</p>
        <p class="empty-description">Try selecting a different filter option.</p>
      </div>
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
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 16px;
  margin-bottom: 12px;
  padding-bottom: 12px;
  border-bottom: 1px solid #f0f0f0;
}

.widget-title span {
  font-size: 16px;
  font-weight: 600;
  color: #1a1a1a;
}

.filter-controls {
  display: flex;
  gap: 12px;
}

.filter-select {
  padding: 6px 12px;
  border: 1px solid #e5e5e5;
  border-radius: 6px;
  font-size: 14px;
  background-color: white;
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
