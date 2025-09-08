// router/index.ts
import { createRouter, createWebHistory } from "vue-router";
import LoginView from "@/pages/auth/Login.vue";
import RegisterView from "@/pages/auth/Register.vue";
import NotFoundView from "@/pages/auth/NotFound.vue";

import adminRoutes from "./admin";
import doctorRoutes from "./doctor";
import patientRoutes from "./patient";

const routes = [
  { path: "/login", name: "Login", component: LoginView },
  { path: "/register", name: "Register", component: RegisterView },
  adminRoutes,
  doctorRoutes,
  patientRoutes,
  { path: "/:catchAll(.*)", name: "not-found", component: NotFoundView },
];

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
});

export default router;
