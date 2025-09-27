<script setup lang="ts">
import { onMounted } from "vue";
import { storeToRefs } from "pinia";
import { useUiStore } from "@/stores/uiStore";
import { useAuthStore } from "@/modules/auth/stores/authStore";
import Sidebar from "@/components/layout/Sidebar.vue";
import Header from "@/components/layout/Header.vue";
import MobileBottomNav from "@/components/layout/MobileBottomNav.vue";
import AddTaskModal from "@/components/common/AddTaskModal.vue";
import AddHabitModal from "@/modules/habits/components/AddHabitModal.vue";
import UpdatePasswordModal from "@/modules/settings/components/UpdatePasswordModal.vue";
import DeleteAccountModal from "@/modules/settings/components/DeleteAccountModal.vue";

const uiStore = useUiStore();
const authStore = useAuthStore();
const { isSidebarOpen } = storeToRefs(uiStore);

onMounted(() => {
  authStore.fetchUser();
});
</script>

<template>
  <div class="app-layout">
    <button
      class="mobile-menu-toggle"
      :class="{ active: isSidebarOpen }"
      @click="uiStore.toggleSidebar"
    >
      <span></span>
    </button>
    <div
      class="sidebar-overlay"
      :class="{ active: isSidebarOpen }"
      @click="uiStore.closeSidebar"
    ></div>
    <Sidebar />
    <main class="main-content">
      <Header />
      <div class="page-content">
        <router-view />
      </div>
    </main>
    <MobileBottomNav />
    <AddTaskModal />
    <AddHabitModal />
    <UpdatePasswordModal />
    <DeleteAccountModal />
  </div>
</template>

<style scoped>
.app-layout {
  display: flex;
  /* Make the layout take up the full viewport height and prevent it from scrolling */
  height: 100vh;
  overflow: hidden;
  background-color: #faf9f8;
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  /* Prevent this container from creating its own scrollbar */
  overflow-y: hidden;
  min-width: 0;
}

.page-content {
  padding: 2rem;
  /* Allow this specific area to grow and fill the available space */
  flex: 1;
  /* Enable a vertical scrollbar ONLY when the content overflows */
  overflow-y: auto;
}

/* --- Mobile Menu Styles (unchanged) --- */
.mobile-menu-toggle {
  display: none;
  position: fixed;
  top: 20px;
  left: 20px;
  z-index: 1001;
  width: 40px;
  height: 40px;
  background: white;
  border: 1px solid #e5e5e5;
  border-radius: 8px;
  cursor: pointer;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.mobile-menu-toggle span {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 20px;
  height: 2px;
  background: #1a1a1a;
  position: relative;
  transition: all 0.3s;
}

.mobile-menu-toggle span::before,
.mobile-menu-toggle span::after {
  content: "";
  position: absolute;
  width: 20px;
  height: 2px;
  background: #1a1a1a;
  transition: all 0.3s;
}

.mobile-menu-toggle span::before {
  top: -6px;
}

.mobile-menu-toggle span::after {
  bottom: -6px;
}

.mobile-menu-toggle.active span {
  background: transparent;
}

.mobile-menu-toggle.active span::before {
  top: 0;
  transform: rotate(45deg);
}

.mobile-menu-toggle.active span::after {
  bottom: 0;
  transform: rotate(-45deg);
}

.sidebar-overlay {
  display: none;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.3);
  z-index: 999;
  /* --- Start of Changes --- */
  opacity: 0;
  visibility: hidden; /* Make it completely non-interactive when hidden */
  transition:
    opacity 0.3s,
    visibility 0.3s;
  /* --- End of Changes --- */
}

.sidebar-overlay.active {
  opacity: 1;
  visibility: visible; /* Make it visible and interactive when active */
}

@media (max-width: 768px) {
  .app-layout {
    height: auto;
    min-height: 100vh;
    overflow: visible;
  }
  .main-content {
    overflow: visible;
  }
  .page-content {
    flex: initial;
    overflow: visible;
  }

  .mobile-menu-toggle {
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .sidebar-overlay {
    display: block;
  }
  .main-content {
    padding-bottom: 70px;
  }
  .page-content {
    padding: 1rem;
    padding-top: 60px;
  }
}
</style>
