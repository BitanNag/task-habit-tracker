<script setup lang="ts">
import { computed } from "vue";
import { useRoute, RouterLink } from "vue-router"; // Import RouterLink
import { ICONS } from "@/core/icons";
import BaseButton from "../common/BaseButton.vue";
import { useUiStore } from "@/stores/uiStore";

const route = useRoute();
const uiStore = useUiStore();

const isTasksPage = computed(() => route.name === "Tasks");
const isHabitsPage = computed(() => route.name === "Habits");
const isSettingsPage = computed(() => route.name === "Settings");
const isNotificationsPage = computed(() => route.name === "Notifications");
</script>

<template>
  <header class="content-header">
    <h1 class="page-title">{{ route.name }}</h1>
    <div class="header-actions">
      <BaseButton v-if="isTasksPage" variant="primary" @click="() => uiStore.openTaskModal()">
        + Add Task
      </BaseButton>
      <BaseButton
        v-else-if="isHabitsPage"
        variant="primary"
        @click="() => uiStore.openHabitModal()"
      >
        + Add Habit
      </BaseButton>
      <div v-else class="default-actions">
        <RouterLink v-if="!isNotificationsPage" to="/notifications" class="icon-btn">
          {{ ICONS.NOTIFICATIONS }}
        </RouterLink>
        <RouterLink v-if="!isSettingsPage" to="/settings" class="icon-btn">
          {{ ICONS.SETTINGS }}
        </RouterLink>
      </div>
    </div>
  </header>
</template>

<style scoped>
.content-header {
  background: white;
  padding: 20px 40px;
  border-bottom: 1px solid #e5e5e5;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-shrink: 0;
}

.page-title {
  font-size: 24px;
  font-weight: 600;
  color: #1a1a1a;
  margin: 0;
  text-transform: capitalize;
}

.header-actions {
  display: flex;
  gap: 12px;
}

.default-actions {
  display: flex;
  gap: 12px;
}

.icon-btn {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  border: 1px solid #e5e5e5;
  background: white;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  font-size: 1.2em;
  text-decoration: none;
  color: #4a4a4a; /* Add color for the icon */
}

.icon-btn:hover {
  background: #f5f5f5;
}

@media (max-width: 768px) {
  .content-header {
    padding: 60px 20px 20px 20px;
  }
}
</style>
