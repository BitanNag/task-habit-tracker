import { defineStore } from "pinia";
import type { Task } from "@/modules/tasks/stores/taskStore";
import type { Habit } from "@/modules/habits/stores/habitStore";

interface UiState {
  isSidebarOpen: boolean;
  isAddTaskModalOpen: boolean;
  taskToEdit: Task | null;
  isAddHabitModalOpen: boolean;
  habitToEdit: Habit | null;
}

export const useUiStore = defineStore("uiStore", {
  state: (): UiState => ({
    isSidebarOpen: false,
    isAddTaskModalOpen: false,
    taskToEdit: null,
    isAddHabitModalOpen: false,
    habitToEdit: null,
  }),
  actions: {
    toggleSidebar() {
      this.isSidebarOpen = !this.isSidebarOpen;
    },
    closeSidebar() {
      this.isSidebarOpen = false;
    },
    openTaskModal(task: Task | null = null) {
      this.taskToEdit = task;
      this.isAddTaskModalOpen = true;
    },
    closeTaskModal() {
      this.isAddTaskModalOpen = false;
      this.taskToEdit = null;
    },
    openHabitModal(habit: Habit | null = null) {
      this.habitToEdit = habit;
      this.isAddHabitModalOpen = true;
    },
    closeHabitModal() {
      this.isAddHabitModalOpen = false;
      this.habitToEdit = null;
    },
  },
});
