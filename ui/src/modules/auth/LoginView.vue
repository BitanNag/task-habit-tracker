<script setup lang="ts">
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "./stores/authStore";
import { ICONS } from "@/core/icons";

const authStore = useAuthStore();
const router = useRouter();

const email = ref("");
const password = ref("");
const errorMessage = ref<string | null>(null);

const handleLogin = async () => {
  console.log("Login button clicked! Attempting to log in...");
  errorMessage.value = null;
  try {
    await authStore.login(email.value, password.value);
    router.push("/");
  } catch (error) {
    errorMessage.value = "Invalid email or password. Please try again.";
    console.error("Login failed:", error);
  }
};
</script>

<template>
  <div class="login-page-wrapper">
    <div class="bg-decoration bg-decoration-1"></div>
    <div class="bg-decoration bg-decoration-2"></div>
    <div class="bg-decoration bg-decoration-3"></div>

    <div class="login-container">
      <div class="logo-section">
        <div class="logo-container">
          <div class="logo-icon">✔</div>
          <span class="logo-text">TaskHabit</span>
        </div>
        <p class="tagline">Track your tasks, build your habits</p>
      </div>

      <div v-if="errorMessage" class="error-message show">
        {{ errorMessage }}
      </div>

      <form @submit.prevent>
        <div class="form-group">
          <label class="form-label" for="email">Email Address</label>
          <div class="input-wrapper">
            <input
              id="email"
              v-model="email"
              type="email"
              class="form-input"
              placeholder="Enter your email"
              required
            />
            <span class="input-icon">{{ ICONS.EMAIL }}</span>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label" for="password">Password</label>
          <div class="input-wrapper">
            <input
              id="password"
              v-model="password"
              type="password"
              class="form-input"
              placeholder="Enter your password"
              required
            />
            <span class="input-icon">{{ ICONS.LOCK }}</span>
          </div>
        </div>

        <button type="submit" class="btn-primary" @click="handleLogin">Log In</button>
      </form>

      <div class="signup-section">
        <p class="signup-text">
          Don't have an account?
          <router-link to="/register" class="signup-link">Sign up for free</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.bg-decoration {
  position: fixed;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
  pointer-events: none;
  z-index: 0;
}
.bg-decoration-1 {
  width: 300px;
  height: 300px;
  top: -150px;
  right: -100px;
}
.bg-decoration-2 {
  width: 200px;
  height: 200px;
  bottom: -100px;
  left: -50px;
}
.bg-decoration-3 {
  width: 150px;
  height: 150px;
  top: 50%;
  left: -75px;
}

.login-page-wrapper {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 20px;
  position: relative;
  overflow: hidden;
}
.login-container {
  width: 100%;
  max-width: 480px;
  background: white;
  border-radius: 24px;
  padding: 48px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
  position: relative;
  z-index: 1;
}
.logo-section {
  text-align: center;
  margin-bottom: 40px;
}
.logo-container {
  display: inline-flex;
  align-items: center;
  gap: 12px;
}
.logo-icon {
  width: 48px;
  height: 48px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 24px;
}
.logo-text {
  font-size: 32px;
  font-weight: 700;
  color: #1a1a1a;
}
.tagline {
  color: #666;
  font-size: 14px;
  margin-top: 8px;
}
.form-group {
  margin-bottom: 24px;
}
.form-label {
  display: block;
  font-size: 14px;
  font-weight: 500;
  color: #4a4a4a;
  margin-bottom: 8px;
}
.input-wrapper {
  position: relative;
}
.form-input {
  width: 100%;
  padding: 14px 16px 14px 44px;
  border: 2px solid #e5e5e5;
  border-radius: 12px;
  font-size: 15px;
  transition: all 0.3s;
  background: white;
  box-sizing: border-box;
}
.form-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
}
.input-icon {
  position: absolute;
  left: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #999;
  font-size: 18px;
}
.btn-primary {
  width: 100%;
  padding: 14px 24px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 12px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s;
}
.signup-section {
  text-align: center;
  padding-top: 24px;
  margin-top: 24px;
  border-top: 1px solid #f0f0f0;
}
.signup-text {
  color: #666;
  font-size: 14px;
}
.signup-link {
  color: #667eea;
  font-weight: 600;
  text-decoration: none;
}
.error-message {
  background: #fee;
  border: 1px solid #fcc;
  color: #c33;
  padding: 12px;
  border-radius: 8px;
  font-size: 13px;
  margin-bottom: 16px;
  text-align: center;
}
</style>
