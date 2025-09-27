import { createRouter, createWebHistory } from "vue-router";
import { useAuthStore } from "@/modules/auth/stores/authStore";

import AppLayout from "@/layouts/AppLayout.vue";
import DashboardView from "@/modules/dashboard/DashboardView.vue";
import TasksView from "@/modules/tasks/TasksView.vue";
import HabitsView from "@/modules/habits/HabitsView.vue";
import CalendarView from "@/modules/calendar/CalendarView.vue";
import AnalyticsView from "@/modules/analytics/AnalyticsView.vue";
import SettingsView from "@/modules/settings/SettingsView.vue";
import LoginView from "@/modules/auth/LoginView.vue";
import RegistrationView from "@/modules/auth/RegistrationView.vue";
import NotificationsView from "@/modules/notifications/NotificationsView.vue";

const routes = [
  {
    path: "/login",
    name: "Login",
    component: LoginView,
  },
  {
    path: "/register",
    name: "Register",
    component: RegistrationView,
  },
  {
    path: "/",
    component: AppLayout,
    meta: { requiresAuth: true },
    children: [
      {
        path: "",
        name: "Dashboard",
        component: DashboardView,
      },
      {
        path: "tasks",
        name: "Tasks",
        component: TasksView,
      },
      {
        path: "habits",
        name: "Habits",
        component: HabitsView,
      },
      {
        path: "calendar",
        name: "Calendar",
        component: CalendarView,
      },
      {
        path: "analytics",
        name: "Analytics",
        component: AnalyticsView,
      },
      {
        path: "settings",
        name: "Settings",
        component: SettingsView,
      },
      {
        path: "notifications",
        name: "Notifications",
        component: NotificationsView,
      },
    ],
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to, from, next) => {
  const authStore = useAuthStore();
  if (to.matched.some((record) => record.meta.requiresAuth)) {
    if (!authStore.isAuthenticated) next({ name: "Login" });
    else next();
  } else {
    next();
  }
});

export default router;
