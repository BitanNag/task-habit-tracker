<script setup lang="ts">
import { onMounted, ref } from "vue";
import { storeToRefs } from "pinia";
import { useTaskStore, type Task } from "../../stores/taskStore";

const taskStore = useTaskStore();
const { tasks, loading, error } = storeToRefs(taskStore);

const newTaskTitle = ref("");

onMounted(() => {
  taskStore.fetchTasks();
});

function handleAddTask() {
  if (newTaskTitle.value.trim() !== "") {
    console.log("Adding task:", newTaskTitle.value);

    taskStore.addTask({ title: newTaskTitle.value });
    newTaskTitle.value = "";
  }
}

function handleToggleComplete(task: Task) {
  taskStore.updateTask({ ...task, completed: !task.completed });
}

function handleDeleteTask(taskId: number) {
  if (confirm("Are you sure you want to delete this task?")) {
    taskStore.deleteTask(taskId);
  }
}
</script>

<template>
  <div class="dashboard">
    <h2>Dashboard</h2>

    <div class="add-task-form">
      <input v-model="newTaskTitle" @keyup.enter="handleAddTask" placeholder="Add a new task..." />
      <button @click="handleAddTask">Add Task</button>
    </div>

    <div v-if="loading" class="loading">Loading tasks...</div>
    <div v-else-if="error" class="error">{{ error }}</div>

    <div v-else class="task-list">
      <h3>Your Tasks</h3>
      <ul v-if="tasks.length > 0">
        <li v-for="task in tasks" :key="task.id" class="task-item">
          <span :class="{ completed: task.completed }" @click="handleToggleComplete(task)">
            {{ task.title }}
          </span>
          <button @click="handleDeleteTask(task.id)" class="delete-btn">Delete</button>
        </li>
      </ul>
      <p v-else>No tasks found. Add one above!</p>
    </div>
  </div>
</template>

<style scoped>
.dashboard {
  max-width: 800px;
  margin: 0 auto;
  padding: 1rem;
}

.add-task-form {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}

.add-task-form input {
  flex-grow: 1;
  padding: 8px;
  font-size: 16px;
}

.loading,
.error {
  color: #888;
  font-style: italic;
  margin-top: 20px;
}

.error {
  color: red;
}

.task-list ul {
  list-style: none;
  padding: 0;
}

.task-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: #f9f9f9;
  border: 1px solid #ddd;
  padding: 10px;
  margin-bottom: 5px;
  border-radius: 4px;
}

.task-item span {
  cursor: pointer;
}

.task-item .completed {
  text-decoration: line-through;
  color: #888;
}

.delete-btn {
  background-color: #ff4d4d;
  color: white;
  border: none;
  padding: 5px 10px;
  border-radius: 4px;
  cursor: pointer;
}

.delete-btn:hover {
  background-color: #cc0000;
}
</style>
