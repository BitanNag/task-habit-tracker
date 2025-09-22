<script setup lang="ts"></script>

<template>
  <header class="content-header">
    <h1 class="page-title">Dashboard</h1>
    <div class="header-actions">
      <button class="icon-btn">🔔</button>
      <button class="icon-btn">⚙️</button>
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
  flex-shrink: 0; /* Prevents header from shrinking */
}

.page-title {
  font-size: 24px;
  font-weight: 600;
  color: #1a1a1a;
  margin: 0;
}

.header-actions {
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
