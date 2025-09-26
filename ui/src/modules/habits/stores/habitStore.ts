import { defineStore } from "pinia";
import apiClient from "@/core/apiClient";
import { useDashboardStore } from "@/modules/dashboard/stores/dashboardStore";

export interface HabitLog {
  id: number;
  completion_date: string;
}

export interface Habit {
  id: number;
  title: string;
  description: string;
  icon: string;
  frequency: string;
  target_time: string | null;
  goal_target: number | null;
  goal_unit: string | null;
  category: string;
  created_at: string;
  logs: any[];
}

export interface NewHabitPayload {
  title: string;
  description: string | null;
  icon: string;
  frequency: string;
  target_time: string | null;
  goal_target: number | null;
  goal_unit: string | null;
  category: string;
}

export interface HabitChoices {
  icons: { [key: string]: string };
  frequencies: { [key: string]: string };
  units: { [key: string]: string };
  categories: { [key: string]: string };
}

export interface UpdateHabitPayload {
  id: number;
  title?: string;
  description?: string | null;
  icon?: string;
  frequency?: string;
  target_time?: string | null;
  goal_target?: number | null;
  goal_unit?: string | null;
  category?: string;
}

interface HabitState {
  habits: Habit[];
  habitChoices: HabitChoices | null;
  loading: boolean;
  error: string | null;
}

const getTodayString = () => new Date().toISOString().split("T")[0]!;

export const useHabitStore = defineStore("habitStore", {
  state: (): HabitState => ({
    habits: [],
    habitChoices: null,
    loading: false,
    error: null,
  }),

  getters: {
    isCompletedToday: (state) => {
      return (habitId: number): boolean => {
        const habit = state.habits.find((h) => h.id === habitId);
        if (!habit) return false;

        const today = getTodayString();
        return habit.logs.some((log) => log.completion_date === today);
      };
    },
  },

  actions: {
    async fetchHabitChoices() {
      if (this.habitChoices) return;
      try {
        const response = await apiClient.get<HabitChoices>("/habit-choices/");
        this.habitChoices = response.data;
      } catch (e) {
        console.error("Failed to fetch habit choices:", e);
      }
    },

    async fetchHabits() {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.get<Habit[]>("/habits/");
        this.habits = response.data;
      } catch (e) {
        this.error = "Failed to fetch habits.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },

    async addHabit(newHabit: NewHabitPayload) {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.post<Habit>("/habits/", newHabit);
        // Add the new habit to the start of the array for instant UI update
        this.habits.unshift(response.data);
      } catch (e) {
        this.error = "Failed to add habit.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },

    async updateHabit(payload: UpdateHabitPayload) {
      this.loading = true;
      this.error = null;
      try {
        // Use PATCH for partial updates
        const response = await apiClient.patch<Habit>(`/habits/${payload.id}/`, payload);
        // Find the index of the habit in the local state
        const index = this.habits.findIndex((habit) => habit.id === payload.id);
        if (index !== -1) {
          // Replace the old habit data with the updated data from the server
          this.habits[index] = response.data;
        }
      } catch (e) {
        this.error = "Failed to update habit.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },

    async deleteHabit(habitId: number) {
      this.loading = true;
      this.error = null;
      try {
        await apiClient.delete(`/habits/${habitId}/`);
        // Remove the habit from the local state
        this.habits = this.habits.filter((habit) => habit.id !== habitId);
      } catch (e) {
        this.error = "Failed to delete habit.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },

    async toggleHabitCompletionForToday(habitId: number) {
      const habit = this.habits.find((h) => h.id === habitId);
      if (!habit) return;

      const today = getTodayString();
      const todaysLog = habit.logs.find((log) => log.completion_date === today);

      if (todaysLog) {
        const logIdToDelete = todaysLog.id;
        habit.logs = habit.logs.filter((log) => log.id !== logIdToDelete);
        try {
          await apiClient.delete(`/habit-logs/${logIdToDelete}/`);
        } catch (error) {
          habit.logs.push(todaysLog);
          console.error("Failed to delete habit log:", error);
        }
      } else {
        const optimisticLog: HabitLog = { id: -1, completion_date: today };
        habit.logs.push(optimisticLog);
        try {
          const response = await apiClient.post<HabitLog>("/habit-logs/", {
            habit: habitId,
            completion_date: today,
          });
          const index = habit.logs.findIndex((log) => log.id === -1);
          if (index !== -1) {
            habit.logs[index] = response.data;
          }
        } catch (error) {
          habit.logs = habit.logs.filter((log) => log.id !== -1);
          console.error("Failed to create habit log:", error);
        }
      }
      const dashboardStore = useDashboardStore();
      dashboardStore.fetchDashboardStats();
    },
  },
});
