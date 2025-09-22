import { defineStore } from "pinia";
import apiClient from "@/core/apiClient";

export interface TimeLog {
  id: number;
  task: number; // The API will return the task ID
  start_time: string;
  end_time: string | null;
  duration: string | null; // e.g., "01:25:30"
}

interface TimeLogState {
  timeLogs: TimeLog[];
  loading: boolean;
  error: string | null;
}

export const useTimeLogStore = defineStore("timeLogStore", {
  state: (): TimeLogState => ({
    timeLogs: [],
    loading: false,
    error: null,
  }),

  actions: {
    async fetchTimeLogs() {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.get("/time-logs/");
        this.timeLogs = response.data;
      } catch (e) {
        this.error = "Failed to fetch time logs.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },
  },
});
