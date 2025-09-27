import { defineStore } from "pinia";
import apiClient from "@/core/apiClient";

export interface Notification {
  id: number;
  message: string;
  notification_type: string;
  is_read: boolean;
  created_at: string;
}

interface NotificationState {
  notifications: Notification[];
  loading: boolean;
  error: string | null;
}

export const useNotificationStore = defineStore("notificationStore", {
  state: (): NotificationState => ({
    notifications: [],
    loading: false,
    error: null,
  }),

  getters: {
    unreadCount(state): number {
      return state.notifications.filter((n) => !n.is_read).length;
    },
  },

  actions: {
    async fetchNotifications() {
      this.loading = true;
      this.error = null;
      try {
        const response = await apiClient.get<Notification[]>("/notifications/");
        this.notifications = response.data;
      } catch (e) {
        this.error = "Failed to fetch notifications.";
        console.error(e);
      } finally {
        this.loading = false;
      }
    },

    async markAsRead(notificationId: number) {
      // Optimistic update for instant UI feedback
      const notification = this.notifications.find((n) => n.id === notificationId);
      if (notification && !notification.is_read) {
        notification.is_read = true;
        try {
          // Send the actual API request
          await apiClient.patch(`/notifications/${notificationId}/`, { is_read: true });
        } catch (e) {
          // Revert on error
          notification.is_read = false;
          console.error("Failed to mark notification as read:", e);
        }
      }
    },

    async markAllAsRead() {
      // Store the original state in case of an error
      const originalNotifications = JSON.parse(JSON.stringify(this.notifications));
      // Optimistic update
      this.notifications.forEach((n) => (n.is_read = true));

      try {
        await apiClient.post("/notifications/mark-all-as-read/");
      } catch (e) {
        // Revert to the original state on error
        this.notifications = originalNotifications;
        console.error("Failed to mark all notifications as read:", e);
      }
    },
  },
});
