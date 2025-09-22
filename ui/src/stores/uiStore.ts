import { defineStore } from "pinia";

interface UiState {
  isSidebarOpen: boolean;
}

export const useUiStore = defineStore("uiStore", {
  state: (): UiState => ({
    isSidebarOpen: false,
  }),
  actions: {
    toggleSidebar() {
      this.isSidebarOpen = !this.isSidebarOpen;
    },
    closeSidebar() {
      this.isSidebarOpen = false;
    },
  },
});
