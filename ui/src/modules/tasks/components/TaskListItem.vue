<script setup lang="ts">
import { computed } from "vue";
import type { Task } from "../stores/taskStore";
import { useTaskStore } from "../stores/taskStore";
import { useUiStore } from "@/stores/uiStore";
import { ICONS } from "@/core/icons";

const props = defineProps<{
  task: Task;
}>();

const taskStore = useTaskStore();
const uiStore = useUiStore();

const priorityClass = computed(() => {
  switch (props.task.priority_display) {
    case "High":
      return "priority-high";
    case "Medium":
      return "priority-medium";
    case "Low":
      return "priority-low";
    default:
      return "";
  }
});

const formattedDueDate = computed(() => {
  if (!props.task.due_date) return "";
  return new Date(props.task.due_date).toLocaleDateString("en-IN", {
    month: "short",
    day: "numeric",
  });
});
</script>

<template>
  <div class="task-item">
    <div
      class="task-checkbox"
      :class="{ completed: task.completed }"
      @click.stop="taskStore.updateTask({ id: task.id, completed: !task.completed })"
    >
      <span v-if="task.completed">✓</span>
    </div>
    <div class="task-content">
      <div class="task-title" :class="{ completed: task.completed }">{{ task.title }}</div>
      <div class="task-meta">
        <span v-if="task.due_date" class="task-due">Due {{ formattedDueDate }}</span>
        <span class="task-category">{{ task.category_display }}</span>
        <span class="priority-indicator" :class="priorityClass">{{ task.priority_display }}</span>
      </div>
    </div>
    <button class="edit-btn" @click.stop="uiStore.openTaskModal(task)">{{ ICONS.EDIT }}</button>
  </div>
</template>

<style scoped>
.task-item {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 16px 8px;
  border-bottom: 1px solid #f0f0f0;
  transition: background-color 0.2s;
}

.edit-btn {
  background: none;
  border: 1px solid transparent;
  border-radius: 6px;
  padding: 4px;
  cursor: pointer;
  font-size: 16px;
  opacity: 0;
  transition: all 0.2s;
}

.task-item:hover .edit-btn {
  opacity: 1;
}

.edit-btn:hover {
  background-color: #f0f0f0;
  border-color: #e5e5e5;
}

.task-checkbox {
  width: 20px;
  height: 20px;
  border: 2px solid #e5e5e5;
  border-radius: 50%;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  cursor: pointer;
}

.task-checkbox.completed {
  background-color: #22c55e;
  border-color: #22c55e;
  color: white;
}

.task-content {
  flex: 1;
  min-width: 0;
}

.task-title {
  font-size: 14px;
  color: #1a1a1a;
  margin-bottom: 6px;
}

.task-title.completed {
  text-decoration: line-through;
  opacity: 0.6;
}

.task-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 12px;
  color: #999;
  align-items: center;
}

.task-due {
  color: #f97316;
  font-weight: 500;
}

.task-category {
  padding: 2px 8px;
  background: #f0f0f0;
  border-radius: 4px;
  font-size: 11px;
}

.priority-indicator {
  font-weight: 500;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 11px;
}

.priority-high {
  color: #ef4444;
  background-color: #fee2e2;
}

.priority-medium {
  color: #f59e0b;
  background-color: #fef3c7;
}

.priority-low {
  color: #22c55e;
  background-color: #dcfce7;
}
</style>
