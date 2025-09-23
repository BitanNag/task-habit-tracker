import { defineStore } from "pinia";
import apiClient from "@/core/apiClient";

export interface Task {
  id: number;
  title: string;
  description: string | null;
  completed: boolean;
  due_date?: string | null;
  priority_display: "High" | "Medium" | "Low";
  category_display: "Work" | "Personal" | "Health" | "Learning";
  created_at: string;
  updated_at: string;
}

export interface NewTaskPayload {
  title: string;
  description: string | null;
  due_date?: string | null;
  priority: "H" | "M" | "L";
  category: "WK" | "PS" | "HL" | "LR";
  tags?: string;
  set_reminder?: boolean;
  is_recurring?: boolean;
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
    todaysIncompleteTasks(state): Task[] {
      const today = new Date().toISOString().split("T")[0];
      if (!today) return [];

      return state.tasks.filter((task) => {
        if (task.completed || !task.due_date) return false;
        return task.due_date.startsWith(today);
      });
    },

    filteredTasks(state): Task[] {
      return state.tasks.filter((task) => {
        const statusMatch =
          state.statusFilter === "All" ||
          (state.statusFilter === "Completed" && task.completed) ||
          (state.statusFilter === "Active" && !task.completed);

        const categoryMatch =
          state.categoryFilter === "All" || state.categoryFilter === task.category_display;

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

    async addTask(newTask: NewTaskPayload) {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.post<Task>("/tasks/", newTask);
        this.tasks.unshift(response.data);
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

    async toggleTaskStatus(taskToUpdate: Task) {
      const task = this.tasks.find((t) => t.id === taskToUpdate.id);
      if (task) task.completed = !task.completed;

      try {
        await apiClient.patch(`/tasks/${taskToUpdate.id}/`, {
          completed: !taskToUpdate.completed,
        });
      } catch (e) {
        this.error = "Failed to update task status.";
        console.error(e);
        if (task) task.completed = taskToUpdate.completed;
      }
    },
  },
});
