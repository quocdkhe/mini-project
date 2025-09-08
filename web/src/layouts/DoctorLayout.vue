<script lang="ts" setup>
import { ref } from "vue";
import { logout } from "@/utils/auth";
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import type { UserSession } from "@/types/index";
import { CREATE_SCHEDULES, SCHEDULES, DOCTOR_ACCOUNT } from "@/utils/urlPath";
const router = useRouter();
const toast = useToast();

const handleLogout = () => {
  logout(toast, router);
};

const drawer = ref(true);
const userString = localStorage.getItem("user");
const user: UserSession | null = userString ? JSON.parse(userString) : null;

const name = ref(user?.name);
const role = user?.role == "admin" ? ref("Admin") : ref("Bác sĩ");
const avatar = ref(user?.avatar);
</script>

<template lang="pug">
v-app
  v-navigation-drawer(v-model="drawer" class="bg-black text-white")
    v-list-item(
      lines="two"
      :prepend-avatar="avatar"
      :subtitle="role"
      :title="name"
    )
    v-divider

    v-list(density="compact" nav)
      v-list-item(
        :to="SCHEDULES.path"
        prepend-icon="mdi-checkbox-marked"
        title="Quản lí lịch khám"
        value="manage"
      )
      v-list-item(
        :to="CREATE_SCHEDULES.path"
        prepend-icon="mdi-calendar"
        title="Lên lịch khám"
        value="schedule"
      )
      v-list-item(
        :to="DOCTOR_ACCOUNT.path"
        prepend-icon="mdi-account"
        title="Tài khoản của tôi"
        value="account"
      )

  v-app-bar
    v-app-bar-nav-icon(@click="drawer = !drawer")
    v-spacer
    v-btn(icon)
      v-icon(@click="handleLogout") mdi-logout

  v-main
    router-view
</template>

<style lang="scss" scoped>
.v-list-item--active {
  background-color: #4483f7;
}
</style>
