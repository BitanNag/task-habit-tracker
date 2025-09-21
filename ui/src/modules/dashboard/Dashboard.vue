<script setup lang="ts">
import { onMounted } from "vue";
import { storeToRefs } from "pinia";
import { useTaskStore } from "../../stores/taskStore";

const taskStore = useTaskStore();

const { tasks, loading, error } = storeToRefs(taskStore);

onMounted(() => {
  taskStore.fetchTasks();
});
</script>

<template>
  <div class="dashboard">
    <h2>Dashboard</h2>

    <div v-if="loading" class="loading">Loading tasks...</div>

    <div v-else-if="error" class="error">{{ error }}</div>

    <div v-else class="task-list">
      <h3>Your Tasks</h3>
      <ul>
        <li v-for="task in tasks" :key="task.id" class="task-item">
          <span :class="{ completed: task.completed }">{{ task.title }}</span>
        </li>
      </ul>
    </div>
  </div>
</template>

<style scoped>
.dashboard {
  padding: 1rem;
}

.loading,
.error {
  color: #888;
  font-style: italic;
}

.error {
  color: red;
}

.task-list ul {
  list-style: none;
  padding: 0;
}

.task-item {
  background-color: #f9f9f9;
  border: 1px solid #ddd;
  padding: 10px;
  margin-bottom: 5px;
  border-radius: 4px;
}

.task-item .completed {
  text-decoration: line-through;
  color: #888;
}
</style>
