import { defineStore } from "pinia";
import type { Task } from "@/modules/tasks/stores/taskStore";

interface UiState {
  isSidebarOpen: boolean;
  isAddTaskModalOpen: boolean;
  taskToEdit: Task | null;
}

export const useUiStore = defineStore("uiStore", {
  state: (): UiState => ({
    isSidebarOpen: false,
    isAddTaskModalOpen: false,
    taskToEdit: null,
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
  },
});
