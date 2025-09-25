<script setup lang="ts">
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "./stores/authStore";
import { ICONS } from "@/core/icons";

const authStore = useAuthStore();
const router = useRouter();

const username = ref(""); // Add a ref for the username
const email = ref("");
const password = ref("");
const password2 = ref(""); // For password confirmation
const errorMessage = ref<string | null>(null);
const successMessage = ref<string | null>(null);

const handleRegister = async () => {
  errorMessage.value = null;
  successMessage.value = null;

  // Basic client-side validation
  if (password.value !== password2.value) {
    errorMessage.value = "Passwords do not match.";
    return;
  }

  try {
    await authStore.register(username.value, email.value, password.value, password2.value);
    successMessage.value = "Registration successful! Redirecting to login...";

    // Redirect to login page after a short delay
    setTimeout(() => {
      router.push("/login");
    }, 2000);
  } catch (error: any) {
    // Handle specific errors from the backend
    if (error.response?.data) {
      errorMessage.value = Object.values(error.response.data).flat().join(" ");
    } else {
      errorMessage.value = "An unknown error occurred during registration.";
    }
    console.error("Registration failed:", error);
  }
};
</script>

<template>
  <div class="login-page-wrapper">
    <div class="login-container">
      <div class="logo-section">
        <div class="logo-container">
          <div class="logo-icon">✔</div>
          <span class="logo-text">TaskHabit</span>
        </div>
        <p class="tagline">Create your account</p>
      </div>

      <div v-if="errorMessage" class="error-message show">
        {{ errorMessage }}
      </div>
      <div v-if="successMessage" class="success-message show">
        {{ successMessage }}
      </div>

      <form @submit.prevent="handleRegister">
        <div class="form-group">
          <label class="form-label" for="username">Username</label>
          <div class="input-wrapper">
            <input
              id="username"
              v-model="username"
              type="text"
              class="form-input"
              placeholder="Choose a username"
              required
            />
            <span class="input-icon">👤</span>
          </div>
        </div>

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
              placeholder="Create a password"
              required
            />
            <span class="input-icon">{{ ICONS.LOCK }}</span>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label" for="password2">Confirm Password</label>
          <div class="input-wrapper">
            <input
              id="password2"
              v-model="password2"
              type="password"
              class="form-input"
              placeholder="Confirm your password"
              required
            />
            <span class="input-icon">{{ ICONS.LOCK }}</span>
          </div>
        </div>

        <button type="submit" class="btn-primary">Create Account</button>
      </form>

      <div class="signup-section">
        <p class="signup-text">
          Already have an account?
          <router-link to="/login" class="signup-link">Log In</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* Scoped styles are copied from LoginView for consistency */
.login-page-wrapper {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 20px;
}
.login-container {
  width: 100%;
  max-width: 480px;
  background: white;
  border-radius: 24px;
  padding: 48px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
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
.error-message,
.success-message {
  border: 1px solid;
  padding: 12px;
  border-radius: 8px;
  font-size: 13px;
  margin-bottom: 16px;
  text-align: center;
}
.error-message {
  background: #fee;
  border-color: #fcc;
  color: #c33;
}
.success-message {
  background: #d4edda;
  border-color: #c3e6cb;
  color: #155724;
}
</style>
