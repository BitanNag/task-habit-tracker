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

    async addTask(newTask: { title: string; description?: string }) {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.post("/tasks/", newTask);
        this.tasks.push(response.data);
      } catch (e) {
        this.error = "Failed to add task.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },

    async updateTask(updatedTask: Task) {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.put(`/tasks/${updatedTask.id}/`, updatedTask);
        const index = this.tasks.findIndex((task) => task.id === updatedTask.id);
        if (index !== -1) this.tasks[index] = response.data;
      } catch (e) {
        this.error = "Failed to update task.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },

    async deleteTask(taskId: number) {
      this.loading = true;
      this.error = null;
      try {
        await apiClient.delete(`/tasks/${taskId}/`);
        this.tasks = this.tasks.filter((task) => task.id !== taskId);
      } catch (e) {
        this.error = "Failed to delete task.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },
  },
});
