import { defineStore } from "pinia";
import apiClient from "../core/apiClient";

export interface Task {
  id: number;
  title: string;
  description: string | null;
  completed: boolean;
  due_date?: string | null;
  priority: "High" | "Medium" | "Low";
  category: "Work" | "Personal" | "Health" | "Learning";
  created_at: string;
  updated_at: string;
}

type StatusFilter = "All" | "Active" | "Completed";
type CategoryFilter = "All" | "Work" | "Personal" | "Health" | "Learning";

interface TaskState {
  tasks: Task[];
  loading: boolean;
  error: string | null;
  statusFilter: StatusFilter;
  categoryFilter: CategoryFilter;
}

export const useTaskStore = defineStore("taskStore", {
  state: (): TaskState => ({
    tasks: [],
    loading: false,
    error: null,
    statusFilter: "All",
    categoryFilter: "All",
  }),

  getters: {
    incompleteTasks(): Task[] {
      return this.tasks.filter((task) => !task.completed);
    },

    filteredTasks(state): Task[] {
      return state.tasks.filter((task) => {
        const statusMatch =
          state.statusFilter === "All" ||
          (state.statusFilter === "Completed" && task.completed) ||
          (state.statusFilter === "Active" && !task.completed);

        const categoryMatch =
          state.categoryFilter === "All" || state.categoryFilter === task.category;

        return statusMatch && categoryMatch;
      });
    },
  },

  actions: {
    async fetchTasks() {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.get<Task[]>("/tasks/");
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
