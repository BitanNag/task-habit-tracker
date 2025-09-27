<script setup lang="ts">
import { computed } from "vue";
import type { Notification } from "../stores/notificationsStore.ts";
import { useNotificationStore } from "../stores/notificationsStore.ts";
import BaseButton from "@/components/common/BaseButton.vue";

const props = defineProps<{
  notification: Notification;
}>();

const notificationStore = useNotificationStore();

// Formats the timestamp into a relative, human-readable format
const formattedTimestamp = computed(() => {
  const notificationDate = new Date(props.notification.created_at);
  const now = new Date();
  const diffSeconds = Math.round((now.getTime() - notificationDate.getTime()) / 1000);
  const diffMinutes = Math.round(diffSeconds / 60);
  const diffHours = Math.round(diffMinutes / 60);
  const diffDays = Math.round(diffHours / 24);

  if (diffSeconds < 60) return `${diffSeconds}s ago`;
  if (diffMinutes < 60) return `${diffMinutes}m ago`;
  if (diffHours < 24) return `${diffHours}h ago`;
  if (diffDays < 7) return `${diffDays}d ago`;
  return notificationDate.toLocaleDateString();
});
</script>

<template>
  <div class="notification-item" :class="{ unread: !notification.is_read }">
    <div class="status-dot"></div>
    <div class="notification-content">
      <p class="message">{{ notification.message }}</p>
      <span class="timestamp">{{ formattedTimestamp }}</span>
    </div>
    <BaseButton
      v-if="!notification.is_read"
      variant="secondary"
      class="mark-read-btn"
      @click="notificationStore.markAsRead(notification.id)"
    >
      Mark as Read
    </BaseButton>
  </div>
</template>

<style scoped>
.notification-item {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 16px;
  border-bottom: 1px solid #f0f0f0;
  transition: background-color 0.2s;
}

.notification-item:last-child {
  border-bottom: none;
}

/* Style for unread notifications */
.notification-item.unread {
  background-color: #f7f9ff;
}

.status-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background-color: transparent;
  flex-shrink: 0;
}

.notification-item.unread .status-dot {
  background-color: #667eea;
}

.notification-content {
  flex: 1;
}

.message {
  font-size: 14px;
  color: #1a1a1a;
  margin: 0 0 4px 0;
}

.timestamp {
  font-size: 12px;
  color: #999;
}

.mark-read-btn {
  font-size: 12px;
  padding: 4px 10px;
}
</style>
