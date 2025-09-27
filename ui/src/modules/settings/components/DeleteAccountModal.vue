<script setup lang="ts">
import { ref } from "vue";
import { storeToRefs } from "pinia";
import { useUiStore } from "@/stores/uiStore";
import { useAuthStore } from "@/modules/auth/stores/authStore";
import BaseButton from "@/components/common/BaseButton.vue";

const uiStore = useUiStore();
const authStore = useAuthStore();
const { isDeleteAccountModalOpen } = storeToRefs(uiStore);

const password = ref("");
const errorMessage = ref<string | null>(null);
const isLoading = ref(false);

const handleSubmit = async () => {
  errorMessage.value = null;
  isLoading.value = true;
  try {
    await authStore.deleteAccount(password.value);
  } catch (error: any) {
    errorMessage.value = "Incorrect password. Account not deleted.";
  } finally {
    isLoading.value = false;
  }
};

const handleClose = () => {
  uiStore.closeDeleteAccountModal();
  password.value = "";
  errorMessage.value = null;
};
</script>

<template>
  <Transition name="fade">
    <div v-if="isDeleteAccountModalOpen" class="modal-overlay" @click.self="handleClose">
      <form class="modal-container" @submit.prevent="handleSubmit">
        <div class="modal-header">
          <h2 class="modal-title">Delete Account</h2>
          <button type="button" class="close-btn" @click="handleClose">×</button>
        </div>
        <div class="modal-body">
          <p class="warning-text">
            This action is irreversible. All your tasks, habits, and data will be permanently
            deleted. Please enter your password to confirm.
          </p>
          <div v-if="errorMessage" class="error-message">{{ errorMessage }}</div>
          <div class="form-group">
            <label class="form-label" for="delete-password">Password</label>
            <input
              id="delete-password"
              v-model="password"
              type="password"
              class="form-input"
              required
            />
          </div>
        </div>
        <div class="modal-footer">
          <BaseButton type="button" variant="secondary" @click="handleClose"> Cancel </BaseButton>
          <BaseButton type="submit" class="delete-btn" :disabled="isLoading">
            {{ isLoading ? "Deleting..." : "Permanently Delete Account" }}
          </BaseButton>
        </div>
      </form>
    </div>
  </Transition>
</template>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1001;
  padding: 1rem;
}
.modal-container {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 450px;
}
.modal-header {
  padding: 16px 24px;
  border-bottom: 1px solid #e5e5e5;
}
.modal-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0;
  color: #dc2626;
}
.close-btn {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: #999;
  position: absolute;
  top: 12px;
  right: 16px;
}
.modal-body {
  padding: 24px;
}
.warning-text {
  font-size: 14px;
  color: #4a4a4a;
  line-height: 1.5;
  margin-bottom: 20px;
}
.form-group {
  margin-bottom: 20px;
}
.form-label {
  display: block;
  font-size: 14px;
  font-weight: 500;
  margin-bottom: 8px;
}
.form-input {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid #e5e5e5;
  border-radius: 8px;
  font-size: 14px;
  box-sizing: border-box;
}
.modal-footer {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  padding: 16px 24px;
  border-top: 1px solid #e5e5e5;
}
.delete-btn {
  background-color: #dc2626;
  color: white;
}
.delete-btn:hover:not(:disabled) {
  background-color: #b91c1c;
}
.error-message {
  padding: 12px;
  border-radius: 8px;
  font-size: 14px;
  margin-bottom: 16px;
  text-align: center;
  background-color: #fee2e2;
  color: #b91c1c;
}
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
