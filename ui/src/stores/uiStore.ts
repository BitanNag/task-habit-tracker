import { defineStore } from "pinia";

interface UiState {
  isSidebarOpen: boolean;
  isAddTaskModalOpen: boolean;
}

export const useUiStore = defineStore("uiStore", {
  state: (): UiState => ({
    isSidebarOpen: false,
    isAddTaskModalOpen: false,
  }),
  actions: {
    toggleSidebar() {
      this.isSidebarOpen = !this.isSidebarOpen;
    },
    closeSidebar() {
      this.isSidebarOpen = false;
    },
    openAddTaskModal() {
      this.isAddTaskModalOpen = true;
    },
    closeAddTaskModal() {
      this.isAddTaskModalOpen = false;
    },
  },
});
