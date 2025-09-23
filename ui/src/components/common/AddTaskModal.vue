<script setup lang="ts">
import { ref, watch } from "vue";
import { storeToRefs } from "pinia";
import { useUiStore } from "@/stores/uiStore";
import { useTaskStore, type NewTaskPayload } from "@/modules/tasks/stores/taskStore";
import BaseButton from "./BaseButton.vue";

const uiStore = useUiStore();
const taskStore = useTaskStore();
const { isAddTaskModalOpen } = storeToRefs(uiStore);

// Separate refs for date and time are required initially
const dueDate = ref("");
const dueTime = ref("");

const getInitialState = (): Omit<NewTaskPayload, "due_date"> => ({
  title: "",
  description: "",
  priority: "M",
  category: "PS",
  tags: "",
  set_reminder: false,
  is_recurring: false,
});

const newTask = ref(getInitialState());

const handleAddTask = async () => {
  if (!newTask.value.title) {
    alert("Title is required!");
    return;
  }

  // Combines date and time only if both are set
  let combinedDateTime: string | undefined;
  if (dueDate.value) {
    const time = dueTime.value || "00:00:00"; // Default to start of day if time is empty
    combinedDateTime = new Date(`${dueDate.value}T${time}`).toISOString();
  } else combinedDateTime = undefined; // No date, so send undefined

  await taskStore.addTask({
    ...newTask.value,
    due_date: combinedDateTime,
  });

  uiStore.closeAddTaskModal();
};

watch(isAddTaskModalOpen, (isOpen) => {
  if (isOpen) {
    newTask.value = getInitialState();
    dueDate.value = "";
    dueTime.value = "";
  }
});
</script>

<template>
  <Transition name="fade">
    <div v-if="isAddTaskModalOpen" class="modal-overlay" @click.self="uiStore.closeAddTaskModal">
      <form class="modal-container" @submit.prevent="handleAddTask">
        <div class="modal-header">
          <h2 class="modal-title">Add New Task</h2>
          <button type="button" class="close-btn" @click="uiStore.closeAddTaskModal">×</button>
        </div>
        <div class="modal-body">
          <div class="form-group">
            <label class="form-label" for="task-title">Task Title</label>
            <input
              id="task-title"
              v-model="newTask.title"
              type="text"
              class="form-input"
              placeholder="e.g., Finish monthly reporting"
              required
            />
          </div>
          <div class="form-group">
            <label class="form-label" for="task-description">Description</label>
            <textarea
              id="task-description"
              v-model="newTask.description"
              class="form-textarea"
              placeholder="Add more details..."
              rows="3"
            ></textarea>
          </div>

          <div class="form-row">
            <div class="form-group">
              <label class="form-label" for="task-due-date">Due Date</label>
              <input id="task-due-date" v-model="dueDate" type="date" class="form-input" />
            </div>
            <div class="form-group">
              <label class="form-label" for="task-due-time">Due Time</label>
              <input id="task-due-time" v-model="dueTime" type="time" class="form-input" />
            </div>
          </div>

          <div class="form-row">
            <div class="form-group">
              <label class="form-label" for="task-priority">Priority</label>
              <select id="task-priority" v-model="newTask.priority" class="form-input">
                <option value="L">Low</option>
                <option value="M">Medium</option>
                <option value="H">High</option>
              </select>
            </div>
            <div class="form-group">
              <label class="form-label" for="task-category">Category</label>
              <select id="task-category" v-model="newTask.category" class="form-input">
                <option value="WK">Work</option>
                <option value="PS">Personal</option>
                <option value="HL">Health</option>
                <option value="LR">Learning</option>
              </select>
            </div>
          </div>

          <div class="form-group">
            <label class="form-label" for="task-tags">Tags</label>
            <input
              id="task-tags"
              v-model="newTask.tags"
              type="text"
              class="form-input"
              placeholder="Add tags separated by commas"
            />
          </div>

          <div class="checkbox-group">
            <label class="checkbox-label">
              <input v-model="newTask.set_reminder" type="checkbox" class="form-checkbox" />
              Set reminder
            </label>
            <label class="checkbox-label">
              <input v-model="newTask.is_recurring" type="checkbox" class="form-checkbox" />
              Recurring task
            </label>
          </div>
        </div>
        <div class="modal-footer">
          <BaseButton type="button" variant="secondary" @click="uiStore.closeAddTaskModal">
            Cancel
          </BaseButton>
          <BaseButton type="submit" variant="primary">Create Task</BaseButton>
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
  align-items: flex-start;
  justify-content: center;
  z-index: 1001;
  overflow-y: auto;
  padding: 2rem 1rem;
}

.modal-container {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 500px;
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

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

@media (max-width: 768px) {
  .form-row {
    grid-template-columns: 1fr;
    gap: 0;
  }
  .form-row .form-group {
    margin-bottom: 20px;
  }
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

.checkbox-group {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  cursor: pointer;
}

.form-checkbox {
  width: 16px;
  height: 16px;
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
