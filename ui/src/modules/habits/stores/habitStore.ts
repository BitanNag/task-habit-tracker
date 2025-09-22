import { defineStore } from "pinia";
import apiClient from "@/core/apiClient";

export interface HabitLog {
  id: number;
  completion_date: string; // Dates will come as ISO strings from the API
}

export interface Habit {
  id: number;
  title: string;
  description: string;
  created_at: string;
  logs: HabitLog[];
}

interface HabitState {
  habits: Habit[];
  loading: boolean;
  error: string | null;
}

export const useHabitStore = defineStore("habitStore", {
  state: (): HabitState => ({
    habits: [],
    loading: false,
    error: null,
  }),

  getters: {
    // Getter to check if a habit was completed today
    isCompletedToday: (state) => {
      return (habitId: number): boolean => {
        const habit = state.habits.find((h) => h.id === habitId);
        if (!habit) return false;

        const today = new Date().toISOString().split("T")[0];
        return habit.logs.some((log) => log.completion_date === today);
      };
    },
  },

  actions: {
    async fetchHabits() {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.get("/habits/");
        this.habits = response.data;
      } catch (e) {
        this.error = "Failed to fetch habits.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },
  },
});
