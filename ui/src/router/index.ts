import { createRouter, createWebHistory } from "vue-router";
import DashboardView from "../modules/dashboard/DashboardView.vue";
import TasksView from "../modules/tasks/TasksView.vue";
import HabitsView from "../modules/habits/HabitsView.vue";
import CalendarView from "../modules/calendar/CalendarView.vue";

const routes = [
  {
    path: "/",
    name: "Dashboard",
    component: DashboardView,
  },
  {
    path: "/tasks",
    name: "Tasks",
    component: TasksView,
  },
  {
    path: "/habits",
    name: "Habits",
    component: HabitsView,
  },
  {
    path: "/calendar",
    name: "Calendar",
    component: CalendarView,
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
