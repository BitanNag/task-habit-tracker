import { defineStore } from "pinia";
import apiClient from "@/core/apiClient";

interface StatDetail {
  value: string | number;
  trend: string;
  trend_direction: "up" | "down" | "neutral";
}

export interface DashboardStats {
  tasks_today: StatDetail;
  completion_rate: StatDetail;
  day_streak: StatDetail;
  habits_done: StatDetail;
}

interface DashboardState {
  stats: DashboardStats | null;
  loading: boolean;
  error: string | null;
}

export const useDashboardStore = defineStore("dashboardStore", {
  state: (): DashboardState => ({
    stats: null,
    loading: false,
    error: null,
  }),

  actions: {
    async fetchDashboardStats() {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.get("/dashboard-stats/");
        this.stats = response.data;
      } catch (e) {
        this.error = "Failed to fetch dashboard stats.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },
  },
});
