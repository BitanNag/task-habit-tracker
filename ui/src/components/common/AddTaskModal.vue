<script setup lang="ts">
import { ref, watch, computed } from "vue";
import { storeToRefs } from "pinia";
import { useUiStore } from "@/stores/uiStore";
import {
  useTaskStore,
  type NewTaskPayload,
  type UpdateTaskPayload,
} from "@/modules/tasks/stores/taskStore";
import BaseButton from "./BaseButton.vue";

const uiStore = useUiStore();
const taskStore = useTaskStore();
// Get taskToEdit from the store
const { isAddTaskModalOpen, taskToEdit } = storeToRefs(uiStore);

// A computed property to check if we are in "edit" mode
const isEditMode = computed(() => !!taskToEdit.value);

const priorityMap = {
  High: "H",
  Medium: "M",
  Low: "L",
} as const;

const categoryMap = {
  Work: "WK",
  Personal: "PS",
  Health: "HL",
  Learning: "LR",
} as const;

type PriorityValue = (typeof priorityMap)[keyof typeof priorityMap];

type CategoryValue = (typeof categoryMap)[keyof typeof categoryMap];

const getShortCode = (
  value: string | undefined,
  type: "priority" | "category"
): PriorityValue | CategoryValue | "" => {
  if (!value) return "";

  if (type === "priority") {
    const key = value as keyof typeof priorityMap;
    return priorityMap[key] || "";
  } else {
    const key = value as keyof typeof categoryMap;
    return categoryMap[key] || "";
  }
};

const getInitialState = (): Omit<NewTaskPayload, "due_date"> & {
  due_date_only: string;
  due_time_only: string;
} => ({
  title: "",
  description: "",
  priority: "M",
  category: "PS",
  tags: "",
  set_reminder: false,
  is_recurring: false,
  due_date_only: "",
  due_time_only: "",
});

const formState = ref(getInitialState());

const handleSubmit = async () => {
  if (!formState.value.title) {
    alert("Title is required!");
    return;
  }

  const combinedDateTime = formState.value.due_date_only
    ? new Date(
        `${formState.value.due_date_only}T${formState.value.due_time_only || "00:00:00"}`
      ).toISOString()
    : undefined;

  if (isEditMode.value && taskToEdit.value) {
    const payload: UpdateTaskPayload = {
      id: taskToEdit.value.id,
      title: formState.value.title,
      description: formState.value.description,
      priority: formState.value.priority,
      category: formState.value.category,
      due_date: combinedDateTime,
      tags: formState.value.tags,
      set_reminder: formState.value.set_reminder,
      is_recurring: formState.value.is_recurring,
    };
    await taskStore.updateTask(payload);
  } else {
    const payload: NewTaskPayload = {
      title: formState.value.title,
      description: formState.value.description,
      priority: formState.value.priority,
      category: formState.value.category,
      due_date: combinedDateTime,
      tags: formState.value.tags,
      set_reminder: formState.value.set_reminder,
      is_recurring: formState.value.is_recurring,
    };
    await taskStore.addTask(payload);
  }

  uiStore.closeTaskModal();
};

watch(isAddTaskModalOpen, (isOpen) => {
  if (isOpen) {
    if (isEditMode.value && taskToEdit.value) {
      const [date = "", time = ""] = taskToEdit.value.due_date
        ? taskToEdit.value.due_date.split("T")
        : [];

      formState.value = {
        title: taskToEdit.value.title,
        description: taskToEdit.value.description || "",
        priority: getShortCode(taskToEdit.value.priority_display, "priority") as "H" | "M" | "L",
        category: getShortCode(taskToEdit.value.category_display, "category") as
          | "WK"
          | "PS"
          | "HL"
          | "LR",
        tags: "",
        set_reminder: false,
        is_recurring: false,
        due_date_only: date,
        due_time_only: time.substring(0, 5),
      };
    } else {
      formState.value = getInitialState();
    }
  }
});
</script>

<template>
  <Transition name="fade">
    <div v-if="isAddTaskModalOpen" class="modal-overlay" @click.self="uiStore.closeTaskModal">
      <form class="modal-container" @submit.prevent="handleSubmit">
        <div class="modal-header">
          <h2 class="modal-title">{{ isEditMode ? "Edit Task" : "Add New Task" }}</h2>
          <button type="button" class="close-btn" @click="uiStore.closeTaskModal">×</button>
        </div>
        <div class="modal-body">
          <div class="form-group">
            <label class="form-label" for="task-title">Task Title</label>
            <input
              id="task-title"
              v-model="formState.title"
              type="text"
              class="form-input"
              required
            />
          </div>
          <div class="form-group">
            <label class="form-label" for="task-description">Description</label>
            <textarea
              id="task-description"
              v-model="formState.description"
              class="form-textarea"
              rows="3"
            ></textarea>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label class="form-label" for="task-due-date">Due Date</label>
              <input
                id="task-due-date"
                v-model="formState.due_date_only"
                type="date"
                class="form-input"
              />
            </div>
            <div class="form-group">
              <label class="form-label" for="task-due-time">Due Time</label>
              <input
                id="task-due-time"
                v-model="formState.due_time_only"
                type="time"
                class="form-input"
              />
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label class="form-label" for="task-priority">Priority</label>
              <select id="task-priority" v-model="formState.priority" class="form-input">
                <option value="L">Low</option>
                <option value="M">Medium</option>
                <option value="H">High</option>
              </select>
            </div>
            <div class="form-group">
              <label class="form-label" for="task-category">Category</label>
              <select id="task-category" v-model="formState.category" class="form-input">
                <option value="WK">Work</option>
                <option value="PS">Personal</option>
                <option value="HL">Health</option>
                <option value="LR">Learning</option>
              </select>
            </div>
          </div>
        </div>
        <div class="modal-footer">
          <BaseButton type="button" variant="secondary" @click="uiStore.closeTaskModal">
            Cancel
          </BaseButton>
          <BaseButton type="submit" variant="primary">
            {{ isEditMode ? "Save Changes" : "Create Task" }}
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
