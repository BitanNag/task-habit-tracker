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
  id?: number;
  title: string;
  description: string | null;
  due_date?: string | null;
  priority: "H" | "M" | "L";
  category: "WK" | "PS" | "HL" | "LR";
  tags?: string;
  set_reminder?: boolean;
  is_recurring?: boolean;
}

export interface UpdateTaskPayload {
  id: number;
  title?: string;
  description?: string | null;
  due_date?: string | null;
  priority?: "H" | "M" | "L";
  category?: "WK" | "PS" | "HL" | "LR";
  tags?: string;
  set_reminder?: boolean;
  is_recurring?: boolean;
  completed?: boolean;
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

    upcomingTasks(state): Task[] {
      const now = new Date();
      return state.tasks
        .filter((task) => {
          // Task must not be completed and have a due date in the future
          return !task.completed && task.due_date && new Date(task.due_date) >= now;
        })
        .sort((a, b) => {
          // Sort by the soonest due date first
          if (!a.due_date || !b.due_date) return 0;
          return new Date(a.due_date).getTime() - new Date(b.due_date).getTime();
        })
        .slice(0, 5); // Limit to the next 5 upcoming tasks
    },

    missedTasks(state): Task[] {
      const now = new Date();
      return state.tasks
        .filter((task) => {
          // Task must not be completed and have a due date in the past
          return !task.completed && task.due_date && new Date(task.due_date) < now;
        })
        .sort((a, b) => {
          // Sort by the most recently missed task first
          if (!a.due_date || !b.due_date) return 0;
          return new Date(b.due_date).getTime() - new Date(a.due_date).getTime();
        })
        .slice(0, 5); // Limit to the last 5 missed tasks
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

    async updateTask(taskData: UpdateTaskPayload) {
      this.loading = true;
      this.error = null;
      try {
        // Use PATCH for partial updates, which is more efficient
        const response = await apiClient.patch<Task>(`/tasks/${taskData.id}/`, taskData);
        const index = this.tasks.findIndex((task) => task.id === taskData.id);
        if (index !== -1) {
          this.tasks[index] = response.data;
        }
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
