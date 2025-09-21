<script setup lang="ts">
import Sidebar from "../components/layout/Sidebar.vue";
import Header from "../components/layout/Header.vue";
</script>

<template>
  <div class="app-layout">
    <Sidebar />
    <main class="main-content">
      <Header />
      <div class="page-content">
        <router-view />
      </div>
    </main>
  </div>
</template>

<style scoped>
.app-layout {
  display: flex;
  height: 100vh;
  background-color: #faf9f8;
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow-y: auto;
}

.page-content {
  padding: 2rem;
}
</style>
