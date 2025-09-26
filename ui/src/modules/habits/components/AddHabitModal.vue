<script setup lang="ts">
import { onMounted, ref, computed, watch } from "vue";
import { storeToRefs } from "pinia";
import { useUiStore } from "@/stores/uiStore";
import { useHabitStore, type NewHabitPayload, type UpdateHabitPayload } from "../stores/habitStore";
import BaseButton from "@/components/common/BaseButton.vue";

const uiStore = useUiStore();
const habitStore = useHabitStore();
const { isAddHabitModalOpen, habitToEdit } = storeToRefs(uiStore);
const { habitChoices } = storeToRefs(habitStore);

const isEditMode = computed(() => !!habitToEdit.value);

const getInitialState = () => ({
  title: "",
  description: "",
  icon: "TARGET",
  frequency: "DAILY",
  target_time: "",
  goal_target: null as number | null,
  goal_unit: "MINUTES" as string | null,
  category: "OTHER",
});

const formState = ref(getInitialState());

onMounted(() => {
  habitStore.fetchHabitChoices();
});

const handleSubmit = async () => {
  if (!formState.value.title) {
    alert("Title is required!");
    return;
  }

  if (isEditMode.value && habitToEdit.value) {
    const payload: UpdateHabitPayload = {
      id: habitToEdit.value.id,
      ...formState.value,
      target_time: formState.value.target_time || null,
      goal_unit: formState.value.goal_target ? formState.value.goal_unit : null,
    };
    await habitStore.updateHabit(payload);
  } else {
    const payload: NewHabitPayload = {
      ...formState.value,
      target_time: formState.value.target_time || null,
      goal_unit: formState.value.goal_target ? formState.value.goal_unit : null,
    };
    await habitStore.addHabit(payload);
  }

  uiStore.closeHabitModal();
};

watch(habitToEdit, (newHabit) => {
  if (newHabit) {
    formState.value = {
      title: newHabit.title,
      description: newHabit.description || "",
      icon: newHabit.icon,
      frequency: newHabit.frequency,
      target_time: newHabit.target_time || "",
      goal_target: newHabit.goal_target,
      goal_unit: newHabit.goal_unit,
      category: newHabit.category,
    };
  } else formState.value = getInitialState();
});

const selectIcon = (iconCode: string) => {
  formState.value.icon = iconCode;
};
</script>

<template>
  <Transition name="fade">
    <div v-if="isAddHabitModalOpen" class="modal-overlay" @click.self="uiStore.closeHabitModal">
      <form v-if="habitChoices" class="modal-container" @submit.prevent="handleSubmit">
        <div class="modal-header">
          <h2 class="modal-title">{{ isEditMode ? "Edit Habit" : "Add New Habit" }}</h2>
          <button type="button" class="close-btn" @click="uiStore.closeHabitModal">×</button>
        </div>
        <div class="modal-body">
          <div class="form-group">
            <label class="form-label" for="habit-title">Habit Name</label>
            <input
              id="habit-title"
              v-model="formState.title"
              type="text"
              class="form-input"
              placeholder="e.g., Morning Exercise"
              required
            />
          </div>

          <div class="form-group">
            <label class="form-label">Icon</label>
            <div class="icon-selection-grid">
              <button
                type="button"
                v-for="(emoji, code) in habitChoices.icons"
                :key="code"
                @click="selectIcon(String(code))"
                class="icon-option-btn"
                :class="{ selected: formState.icon === code }"
                :title="String(code)"
              >
                {{ emoji }}
              </button>
            </div>
          </div>

          <div class="form-group">
            <label class="form-label" for="habit-description">Description (Optional)</label>
            <textarea
              id="habit-description"
              v-model="formState.description"
              class="form-textarea"
              rows="3"
              placeholder="What's your motivation for this habit?"
            ></textarea>
          </div>

          <div class="form-group">
            <label class="form-label" for="habit-frequency">Frequency</label>
            <select id="habit-frequency" v-model="formState.frequency" class="form-input">
              <option v-for="(label, code) in habitChoices.frequencies" :key="code" :value="code">
                {{ label }}
              </option>
            </select>
          </div>

          <div class="form-group">
            <label class="form-label" for="habit-time">Target Time (Optional)</label>
            <input id="habit-time" v-model="formState.target_time" type="time" class="form-input" />
          </div>

          <div class="form-row">
            <div class="form-group">
              <label class="form-label" for="habit-goal">Goal Target</label>
              <input
                id="habit-goal"
                v-model="formState.goal_target"
                type="number"
                class="form-input"
                placeholder="e.g., 30"
              />
            </div>
            <div class="form-group">
              <label class="form-label" for="habit-unit">Unit</label>
              <select
                id="habit-unit"
                v-model="formState.goal_unit"
                class="form-input"
                :disabled="!formState.goal_target"
              >
                <option v-for="(label, code) in habitChoices.units" :key="code" :value="code">
                  {{ label }}
                </option>
              </select>
            </div>
          </div>

          <div class="form-group">
            <label class="form-label" for="habit-category">Category</label>
            <select id="habit-category" v-model="formState.category" class="form-input">
              <option v-for="(label, code) in habitChoices.categories" :key="code" :value="code">
                {{ label }}
              </option>
            </select>
          </div>
        </div>
        <div class="modal-footer">
          <BaseButton type="button" variant="secondary" @click="uiStore.closeHabitModal">
            Cancel
          </BaseButton>
          <BaseButton type="submit" variant="primary">
            {{ isEditMode ? "Save Changes" : "Create Habit" }}
          </BaseButton>
        </div>
      </form>
    </div>
  </Transition>
</template>

<style scoped>
.icon-selection-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(60px, 1fr));
  gap: 10px;
  margin-top: 8px;
}

.icon-option-btn {
  width: 60px;
  height: 60px;
  background-color: #f9f9f9;
  border: 1px solid #e0e0e0;
  border-radius: 12px;
  font-size: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s ease;
  padding: 0;
}

.icon-option-btn:hover {
  border-color: #667eea;
  box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
}

.icon-option-btn.selected {
  border-color: #667eea;
  background-color: #eef2ff;
  box-shadow: 0 0 0 2px #667eea;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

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

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
