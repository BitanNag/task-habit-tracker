<script setup lang="ts">
import { ref } from "vue";
import { storeToRefs } from "pinia";
import { useUiStore } from "@/stores/uiStore";
import { useAuthStore } from "@/modules/auth/stores/authStore";
import BaseButton from "@/components/common/BaseButton.vue";

const uiStore = useUiStore();
const authStore = useAuthStore();
const { isUpdatePasswordModalOpen } = storeToRefs(uiStore);

const oldPassword = ref("");
const newPassword1 = ref("");
const newPassword2 = ref("");
const errorMessage = ref<string | null>(null);
const successMessage = ref<string | null>(null);

const handleSubmit = async () => {
  errorMessage.value = null;
  successMessage.value = null;

  if (newPassword1.value !== newPassword2.value) {
    errorMessage.value = "New passwords do not match.";
    return;
  }

  try {
    const message = await authStore.updatePassword({
      old_password: oldPassword.value,
      new_password1: newPassword1.value,
      new_password2: newPassword2.value,
    });
    successMessage.value = message;
    // Reset fields after a short delay
    setTimeout(() => {
      handleClose();
    }, 2000);
  } catch (error: any) {
    errorMessage.value = "Failed to update password. Please check your old password and try again.";
    console.error(error);
  }
};

const handleClose = () => {
  uiStore.closeUpdatePasswordModal();
  // Reset all state when closing
  oldPassword.value = "";
  newPassword1.value = "";
  newPassword2.value = "";
  errorMessage.value = null;
  successMessage.value = null;
};
</script>

<template>
  <Transition name="fade">
    <div v-if="isUpdatePasswordModalOpen" class="modal-overlay" @click.self="handleClose">
      <form class="modal-container" @submit.prevent="handleSubmit">
        <div class="modal-header">
          <h2 class="modal-title">Update Password</h2>
          <button type="button" class="close-btn" @click="handleClose">×</button>
        </div>
        <div class="modal-body">
          <div v-if="errorMessage" class="error-message">{{ errorMessage }}</div>
          <div v-if="successMessage" class="success-message">{{ successMessage }}</div>

          <div class="form-group">
            <label class="form-label" for="old-password">Old Password</label>
            <input
              id="old-password"
              v-model="oldPassword"
              type="password"
              class="form-input"
              required
            />
          </div>
          <div class="form-group">
            <label class="form-label" for="new-password">New Password</label>
            <input
              id="new-password"
              v-model="newPassword1"
              type="password"
              class="form-input"
              required
            />
          </div>
          <div class="form-group">
            <label class="form-label" for="confirm-password">Confirm New Password</label>
            <input
              id="confirm-password"
              v-model="newPassword2"
              type="password"
              class="form-input"
              required
            />
          </div>
        </div>
        <div class="modal-footer">
          <BaseButton type="button" variant="secondary" @click="handleClose"> Cancel </BaseButton>
          <BaseButton type="submit" variant="primary"> Save Changes </BaseButton>
        </div>
      </form>
    </div>
  </Transition>
</template>

<style scoped>
/* Using styles consistent with our other modals */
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
  max-width: 400px;
}
.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  border-bottom: 1px solid #e5e5e5;
}
.modal-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0;
}
.close-btn {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: #999;
}
.modal-body {
  padding: 24px;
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
.error-message,
.success-message {
  padding: 12px;
  border-radius: 8px;
  font-size: 14px;
  margin-bottom: 16px;
  text-align: center;
}
.error-message {
  background-color: #fee2e2;
  color: #b91c1c;
}
.success-message {
  background-color: #dcfce7;
  color: #166534;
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
