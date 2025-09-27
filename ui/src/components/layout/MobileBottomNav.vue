<script setup lang="ts">
import { RouterLink } from "vue-router";
import { useUiStore } from "@/stores/uiStore";
import { navLinks } from "@/core/navigation";

const uiStore = useUiStore();
</script>

<template>
  <nav class="mobile-bottom-nav">
    <div class="mobile-bottom-nav-items">
      <RouterLink
        v-for="link in navLinks"
        :key="link.to"
        :to="link.to"
        class="mobile-nav-item"
        @click="uiStore.closeSidebar"
      >
        <span class="mobile-nav-item-icon">{{ link.icon }}</span>
        <span>{{ link.name }}</span>
      </RouterLink>
    </div>
  </nav>
</template>

<style scoped>
.mobile-bottom-nav {
  display: none; /* Hidden by default on desktop */
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: white;
  border-top: 1px solid #e5e5e5;
  padding: 8px 0;
  z-index: 998;
  box-shadow: 0 -2px 8px rgba(0, 0, 0, 0.05);
}

.mobile-bottom-nav-items {
  display: flex;
  justify-content: space-around;
  align-items: center;
}

.mobile-nav-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 8px;
  font-size: 10px;
  color: #999;
  text-decoration: none;
  transition: all 0.2s;
  cursor: pointer;
}

.mobile-nav-item span:last-child {
  white-space: nowrap;
  text-overflow: ellipsis;
  overflow: hidden;
  max-width: 100%;
}

.mobile-nav-item.router-link-exact-active {
  color: #667eea;
}

.mobile-nav-item-icon {
  font-size: 20px;
  margin-bottom: 4px;
}

@media (max-width: 768px) {
  .mobile-bottom-nav {
    display: block;
  }
}
</style>
