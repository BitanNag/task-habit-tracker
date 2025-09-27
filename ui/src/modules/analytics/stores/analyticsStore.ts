import { defineStore } from "pinia";
import apiClient from "@/core/apiClient";

interface StatDetail {
  value: string | number;
  trend: string;
  trend_direction: "up" | "down" | "neutral";
}

export interface AnalyticsStats {
  tasks_completed: StatDetail;
  success_rate: StatDetail;
  best_streak: StatDetail;
  daily_average: StatDetail;
}

export interface ChartPayload {
  task_completion_trend: { labels: string[]; data: number[] };
  category_distribution: { labels: string[]; data: number[] };
  habit_performance: { labels: string[]; data: number[] };
}

// Add this interface for the new heatmap data
export interface HeatmapData {
  habit_id: number;
  title: string;
  completion_dates: string[];
}

interface AnalyticsState {
  stats: AnalyticsStats | null;
  chartData: ChartPayload | null;
  heatmapData: HeatmapData[] | null; // Add heatmap data state
  loading: boolean;
  error: string | null;
}

export const useAnalyticsStore = defineStore("analyticsStore", {
  state: (): AnalyticsState => ({
    stats: null,
    chartData: null,
    heatmapData: null, // Initialize as null
    loading: false,
    error: null,
  }),

  actions: {
    async fetchAnalyticsStats() {
      this.loading = true;
      this.error = null;
      try {
        const [statsResponse, chartsResponse, heatmapResponse] = await Promise.all([
          apiClient.get<AnalyticsStats>("/analytics-stats/"),
          apiClient.get<ChartPayload>("/analytics-charts/"),
          apiClient.get<HeatmapData[]>("/habit-heatmap/"), // Fetch heatmap data
        ]);
        this.stats = statsResponse.data;
        this.chartData = chartsResponse.data;
        this.heatmapData = heatmapResponse.data; // Store heatmap data
      } catch (e) {
        this.error = "Failed to fetch analytics data.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },
  },
});
