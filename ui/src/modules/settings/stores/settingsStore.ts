import { defineStore } from "pinia";
import apiClient from "@/core/apiClient";

export interface UserProfile {
  receives_notifications: boolean;
}

interface SettingsState {
  profile: UserProfile | null;
  loading: boolean;
  error: string | null;
}

export const useSettingsStore = defineStore("settingsStore", {
  state: (): SettingsState => ({
    profile: null,
    loading: false,
    error: null,
  }),
  actions: {
    async fetchProfile() {
      this.loading = true;
      try {
        const response = await apiClient.get<UserProfile>("/user-profile/");
        this.profile = response.data;
      } catch (e) {
        this.error = "Failed to fetch user profile.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },
    async updateProfile(payload: Partial<UserProfile>) {
      if (!this.profile) return;
      // Optimistic update
      const oldState = this.profile.receives_notifications;
      this.profile.receives_notifications = payload.receives_notifications ?? oldState;

      try {
        const response = await apiClient.patch<UserProfile>("/user-profile/", payload);
        this.profile = response.data; // Update with final data from server
      } catch (e) {
        this.profile.receives_notifications = oldState; // Revert on error
        this.error = "Failed to update profile.";
        console.error(e);
      }
    },
  },
});
