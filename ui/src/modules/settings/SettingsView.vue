<script setup lang="ts">
import { onMounted, computed, ref } from "vue"; // import ref
import BaseButton from "@/components/common/BaseButton.vue";
import { useAuthStore } from "@/modules/auth/stores/authStore";
import { useUiStore } from "@/stores/uiStore";
import { useSettingsStore } from "./stores/settingsStore";
import { storeToRefs } from "pinia";
import apiClient from "@/core/apiClient"; // Import apiClient

const authStore = useAuthStore();
const uiStore = useUiStore();
const settingsStore = useSettingsStore();

const { user } = storeToRefs(authStore);
const { profile } = storeToRefs(settingsStore);

const isExporting = ref(false);

const receivesNotifications = computed({
  get: () => profile.value?.receives_notifications ?? false,
  set: (newValue) => {
    settingsStore.updateProfile({ receives_notifications: newValue });
  },
});

const handleExportData = async () => {
  isExporting.value = true;
  try {
    const response = await apiClient.get("/export-data/", {
      responseType: "blob",
    });

    const blob = new Blob([response.data], { type: "application/json" });
    const url = window.URL.createObjectURL(blob);

    // Create a temporary link to trigger the download
    const link = document.createElement("a");
    link.href = url;
    link.setAttribute("download", "taskhabit_data.json");
    document.body.appendChild(link);
    link.click();

    // Clean up by removing the link and revoking the object URL
    document.body.removeChild(link);
    window.URL.revokeObjectURL(url);
  } catch (error) {
    console.error("Failed to export data:", error);
    alert("An error occurred while exporting your data.");
  } finally {
    isExporting.value = false;
  }
};

onMounted(() => {
  settingsStore.fetchProfile();
});
</script>

<template>
  <div class="settings-page">
    <div class="widget">
      <div class="widget-title">Account Settings</div>
      <div class="settings-list">
        <div class="setting-item">
          <div class="setting-info">
            <div class="setting-label">Email Address</div>
            <div class="setting-value">{{ user?.email }}</div>
          </div>
          <BaseButton variant="secondary">Change</BaseButton>
        </div>

        <div class="setting-item">
          <div class="setting-info">
            <div class="setting-label">Password</div>
            <div class="setting-value">Last changed 30 days ago</div>
          </div>
          <BaseButton variant="secondary" @click="uiStore.openUpdatePasswordModal()">
            Update
          </BaseButton>
        </div>

        <div class="setting-item">
          <div class="setting-info">
            <div class="setting-label">Notifications</div>
            <div class="setting-value">Email reminders for tasks and habits</div>
          </div>
          <label class="toggle-switch">
            <input v-if="profile" v-model="receivesNotifications" type="checkbox" />
            <span class="slider"></span>
          </label>
        </div>

        <div class="setting-item">
          <div class="setting-info">
            <div class="setting-label">Export Data</div>
            <div class="setting-value">Download all your tasks and habits</div>
          </div>
          <BaseButton variant="secondary" @click="handleExportData" :disabled="isExporting">
            {{ isExporting ? "Exporting..." : "Export" }}
          </BaseButton>
        </div>
      </div>
    </div>

    <div class="widget danger-zone">
      <div class="widget-title">Danger Zone</div>
      <div class="settings-list">
        <div class="setting-item">
          <div class="setting-info">
            <div class="setting-label danger-label">Delete Account</div>
            <div class="setting-value">Permanently delete your account and all data</div>
          </div>
          <BaseButton class="delete-btn" @click="uiStore.openDeleteAccountModal()">
            Delete
          </BaseButton>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.settings-page {
  max-width: 800px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.widget {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.widget-title {
  font-size: 18px;
  font-weight: 600;
  color: #1a1a1a;
  margin-bottom: 8px;
  padding-bottom: 16px;
  border-bottom: 1px solid #f0f0f0;
}

.setting-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 0;
  border-bottom: 1px solid #f0f0f0;
  gap: 16px;
}

.settings-list .setting-item:last-child {
  border-bottom: none;
  padding-bottom: 0;
}
.settings-list .setting-item:first-child {
  padding-top: 8px;
}

.setting-info {
  flex: 1;
}

.setting-label {
  font-weight: 500;
  margin-bottom: 4px;
  color: #1a1a1a;
}

.setting-value {
  font-size: 14px;
  color: #999;
}

.danger-zone .widget-title {
  color: #dc2626;
}
.danger-label {
  color: #dc2626;
}
.delete-btn {
  background-color: #dc2626;
  color: white;
}
.delete-btn:hover {
  background-color: #b91c1c;
}

.toggle-switch {
  position: relative;
  display: inline-block;
  width: 48px;
  height: 28px;
  flex-shrink: 0;
}

.toggle-switch input {
  opacity: 0;
  width: 0;
  height: 0;
}

.slider {
  position: absolute;
  cursor: pointer;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: #ccc;
  transition: 0.4s;
  border-radius: 28px;
}

.slider:before {
  position: absolute;
  content: "";
  height: 20px;
  width: 20px;
  left: 4px;
  bottom: 4px;
  background-color: white;
  transition: 0.4s;
  border-radius: 50%;
}

input:checked + .slider {
  background-color: #667eea;
}

input:checked + .slider:before {
  transform: translateX(20px);
}
</style>
