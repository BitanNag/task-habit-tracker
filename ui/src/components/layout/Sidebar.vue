<script setup lang="ts">
import { RouterLink, useRouter } from "vue-router";
import { storeToRefs } from "pinia";
import { useUiStore } from "@/stores/uiStore";
import { useAuthStore } from "@/modules/auth/stores/authStore";
import { ICONS } from "@/core/icons";
import BaseButton from "../common/BaseButton.vue";

const uiStore = useUiStore();
const { isSidebarOpen } = storeToRefs(uiStore);

const authStore = useAuthStore();
const { user } = storeToRefs(authStore);
const router = useRouter();

const handleLogout = () => {
  authStore.logout();
  router.push("/login");
};
</script>

<template>
  <aside class="sidebar" :class="{ active: isSidebarOpen }">
    <div class="logo">
      <div class="logo-icon">✓</div>
      <span>TaskHabit</span>
    </div>

    <BaseButton @click="uiStore.openTaskModal" variant="accent" class="new-task-btn">
      + New task
    </BaseButton>

    <nav class="nav-section">
      <RouterLink to="/" class="nav-item" @click="uiStore.closeSidebar">
        <span class="nav-icon">{{ ICONS.DASHBOARD }}</span>
        <span>Dashboard</span>
      </RouterLink>
      <RouterLink to="/tasks" class="nav-item" @click="uiStore.closeSidebar">
        <span class="nav-icon">{{ ICONS.TASKS }}</span>
        <span>My tasks</span>
      </RouterLink>
      <RouterLink to="/habits" class="nav-item" @click="uiStore.closeSidebar">
        <span class="nav-icon">{{ ICONS.HABITS }}</span>
        <span>Habits</span>
      </RouterLink>
      <RouterLink to="/calendar" class="nav-item" @click="uiStore.closeSidebar">
        <span class="nav-icon">{{ ICONS.CALENDAR }}</span>
        <span>Calendar</span>
      </RouterLink>
    </nav>

    <div class="user-section">
      <div v-if="user" class="user-profile">
        <div class="user-avatar">{{ user.username.charAt(0).toUpperCase() }}</div>
        <div>
          <div class="user-name">{{ user.username }}</div>
          <div class="user-plan">{{ user.email }}</div>
        </div>
      </div>
      <BaseButton @click="handleLogout" class="logout-btn"> Logout </BaseButton>
    </div>
  </aside>
</template>

<style scoped>
.sidebar {
  width: 280px;
  background: white;
  border-right: 1px solid #e5e5e5;
  display: flex;
  flex-direction: column;
  padding: 20px;
  flex-shrink: 0;
  height: 100vh;
  overflow-y: auto;
}

.new-task-btn {
  margin-bottom: 25px;
  gap: 5px;
  justify-content: center;
  width: 100%;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 20px;
  font-weight: 600;
  color: #1a1a1a;
  margin-bottom: 30px;
}

.logo-icon {
  width: 32px;
  height: 32px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 18px;
}

.nav-section {
  display: flex;
  flex-direction: column;
  gap: 4px;
  flex-grow: 1;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border-radius: 8px;
  color: #4a4a4a;
  font-size: 14px;
  text-decoration: none;
  transition: background-color 0.2s;
}

.nav-item:hover {
  background: #f5f5f5;
}

.nav-item.router-link-exact-active {
  background: #f0f0f0;
  color: #1a1a1a;
  font-weight: 500;
}

.nav-icon {
  width: 20px;
  height: 20px;
  font-size: 1.2em;
}

.user-section {
  padding-top: 20px;
  border-top: 1px solid #e5e5e5;
  margin-top: auto;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.user-profile {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: 600;
  font-size: 12px;
}

.user-name {
  font-size: 14px;
  font-weight: 500;
}
.user-plan {
  font-size: 12px;
  color: #999;
}

.logout-btn {
  width: 100%;
  background-color: #f5f5f5;
}

@media (max-width: 768px) {
  .sidebar {
    position: fixed;
    top: 0;
    left: 0;
    height: 100%;
    transform: translateX(-100%);
    box-shadow: 2px 0 8px rgba(0, 0, 0, 0.1);
    z-index: 1000;
    transition: transform 0.3s ease;
  }

  .sidebar.active {
    transform: translateX(0);
  }

  .logo {
    justify-content: center;
    margin-bottom: 20px;
    padding-top: 5px;
  }
}
</style>
