<script setup lang="ts">
import { storeToRefs } from "pinia";
import { useUiStore } from "@/stores/uiStore";
import BaseButton from "./BaseButton.vue";

const uiStore = useUiStore();
const { isAddTaskModalOpen } = storeToRefs(uiStore);
</script>

<template>
  <Transition name="fade">
    <div v-if="isAddTaskModalOpen" class="modal-overlay" @click.self="uiStore.closeAddTaskModal">
      <div class="modal-container">
        <div class="modal-header">
          <h2 class="modal-title">Add New Task</h2>
          <button class="close-btn" @click="uiStore.closeAddTaskModal">×</button>
        </div>
        <div class="modal-body">
          <div class="form-group">
            <label class="form-label">Task Title</label>
            <input type="text" class="form-input" placeholder="e.g., Finish monthly reporting" />
          </div>
          <div class="form-group">
            <label class="form-label">Description</label>
            <textarea class="form-textarea" placeholder="Add more details..." rows="3"></textarea>
          </div>
        </div>
        <div class="modal-footer">
          <BaseButton variant="secondary" @click="uiStore.closeAddTaskModal">Cancel</BaseButton>
          <BaseButton variant="primary">Create Task</BaseButton>
        </div>
      </div>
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
}

.modal-container {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 500px;
  margin: 1rem;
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

.form-input,
.form-textarea {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid #e5e5e5;
  border-radius: 8px;
  font-size: 14px;
  box-sizing: border-box;
}
.form-textarea {
  resize: vertical;
}

.modal-footer {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  padding: 16px 24px;
  border-top: 1px solid #e5e5e5;
}

/* Transition styles */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
