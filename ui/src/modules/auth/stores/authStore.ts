import { defineStore } from "pinia";
import { useRouter } from "vue-router";
import apiClient from "@/core/apiClient";
import type { LoginResponse, User, RegistrationPayload, UpdatePasswordPayload } from "../types"; // Import new type

interface AuthState {
  token: string | null;
  isAuthenticated: boolean;
  user: User | null;
}

export const useAuthStore = defineStore("authStore", {
  state: (): AuthState => ({
    token: localStorage.getItem("authToken") || null,
    isAuthenticated: !!localStorage.getItem("authToken"),
    user: null,
  }),
  actions: {
    async fetchUser() {
      if (this.isAuthenticated) {
        try {
          const response = await apiClient.get<User>("/auth/user/");
          this.user = response.data;
        } catch (error) {
          console.error("Failed to fetch user:", error);
          this.logout(); // If fetching user fails, logout
        }
      }
    },

    async login(email: string, password: string) {
      // POST request to the login endpoint
      const response = await apiClient.post<LoginResponse>("/auth/login/", {
        email,
        password,
      });

      const token = response.data.key;
      this.token = token;
      this.isAuthenticated = true;

      // Stored the token in localStorage for persistence
      localStorage.setItem("authToken", token);

      // Setting the token in the headers for all subsequent API requests
      apiClient.defaults.headers.common["Authorization"] = `Token ${token}`;

      await this.fetchUser();
    },

    async register(username: string, email: string, password1: string, password2: string) {
      const payload: RegistrationPayload = {
        username,
        email,
        password1,
        password2,
      };
      await apiClient.post("/auth/registration/", payload);
    },

    // Add this action
    async updatePassword(payload: UpdatePasswordPayload): Promise<string> {
      const response = await apiClient.post<{ detail: string }>("/auth/password/change/", payload);
      return response.data.detail;
    },

    async deleteAccount(password: string) {
      const router = useRouter();
      await apiClient.post("/delete-account/", { password });
      this.logout();
      router.push("/login");
    },

    logout() {
      this.token = null;
      this.isAuthenticated = false;
      localStorage.removeItem("authToken");
      delete apiClient.defaults.headers.common["Authorization"];
    },
  },
});
