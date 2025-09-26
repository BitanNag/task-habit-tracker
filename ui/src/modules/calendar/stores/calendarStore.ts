import { defineStore } from "pinia";
import apiClient from "@/core/apiClient";

export interface CalendarEvent {
  id: string;
  title: string;
  date: string; // "YYYY-MM-DD"
  type: "task" | "habit";
  completed?: boolean;
}

interface CalendarState {
  events: CalendarEvent[];
  loading: boolean;
  error: string | null;
}

export const useCalendarStore = defineStore("calendarStore", {
  state: (): CalendarState => ({
    events: [],
    loading: false,
    error: null,
  }),
  actions: {
    async fetchEvents(year: number, month: number) {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.get<CalendarEvent[]>("/calendar-events/", {
          params: { year, month },
        });
        this.events = response.data;
      } catch (e) {
        this.error = "Failed to fetch calendar events.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },
  },
});
