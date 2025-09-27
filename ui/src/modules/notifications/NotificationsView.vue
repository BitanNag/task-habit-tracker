<script setup lang="ts">
import { onMounted } from "vue";
import { storeToRefs } from "pinia";
import { useNotificationStore } from "./stores/notificationsStore";
import NotificationItem from "./components/NotificationItem.vue";
import BaseButton from "@/components/common/BaseButton.vue";
import { ICONS } from "@/core/icons";

const notificationStore = useNotificationStore();
const { notifications, loading, error, unreadCount } = storeToRefs(notificationStore);

onMounted(() => {
  notificationStore.fetchNotifications();
});
</script>

<template>
  <div class="notifications-page">
    <div class="widget">
      <div class="widget-header">
        <div class="widget-title">
          <span>Notifications</span>
          <span v-if="unreadCount > 0" class="unread-badge">{{ unreadCount }}</span>
        </div>
        <BaseButton
          variant="secondary"
          @click="notificationStore.markAllAsRead"
          :disabled="unreadCount === 0"
        >
          Mark all as read
        </BaseButton>
      </div>

      <div v-if="loading" class="state-message">Loading notifications...</div>
      <div v-else-if="error" class="state-message error">{{ error }}</div>
      <div v-else-if="notifications.length > 0" class="notifications-list">
        <NotificationItem
          v-for="notification in notifications"
          :key="notification.id"
          :notification="notification"
        />
      </div>
      <div v-else class="state-message empty-state">
        <p class="empty-icon">{{ ICONS.NOTIFICATIONS }}</p>
        <p>You have no notifications yet.</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.widget {
  background: white;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  overflow: hidden; /* To keep rounded corners with the list inside */
}

.widget-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  border-bottom: 1px solid #e5e5e5;
}

.widget-title {
  font-size: 18px;
  font-weight: 600;
  color: #1a1a1a;
  display: flex;
  align-items: center;
  gap: 8px;
}

.unread-badge {
  background-color: #667eea;
  color: white;
  font-size: 12px;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 12px;
}

.state-message {
  text-align: center;
  padding: 60px 20px;
  color: #999;
}

.state-message.error {
  color: #dc2626;
}

.empty-icon {
  font-size: 48px;
  margin-bottom: 16px;
}
</style>
