import { defineStore } from "pinia";
import apiClient from "../core/apiClient";

export interface Task {
  id: number;
  title: string;
  description: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

interface TaskState {
  tasks: Task[];
  loading: boolean;
  error: string | null;
}

export const useTaskStore = defineStore("taskStore", {
  state: (): TaskState => ({
    tasks: [],
    loading: false,
    error: null,
  }),

  getters: {
    incompleteTasks(): Task[] {
      return this.tasks.filter((task) => !task.completed);
    },
  },

  actions: {
    async fetchTasks() {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.get("/tasks/");
        this.tasks = response.data;
      } catch (e) {
        this.error = "Failed to fetch tasks.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },
  },
});
