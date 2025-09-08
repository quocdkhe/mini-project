<script lang="ts" setup>
import { ref } from "vue";
import { logout } from "@/utils/auth";
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import type { UserSession } from "@/types/index";
import {
  ACCOUNT_MANAGEMENT,
  CLINIC_LIST,
  SPEC_LIST,
  ADMIN_ACCOUNT,
} from "@/utils/urlPath";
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
        :to="ACCOUNT_MANAGEMENT.path"
        prepend-icon="mdi-account-cog"
        title="Quản lí tài khoản"
        value="account"
      )
      v-list-item(
        :to="CLINIC_LIST.path"
        prepend-icon="mdi-hospital-building"
        title="Các cơ sở khám chữa bệnh"
        value="clinic"
      )
      v-list-item(
        prepend-icon="mdi-stethoscope"
        :to="SPEC_LIST.path"
        title="Các chuyên khoa"
        value="specification"
      )
      v-list-item(
        prepend-icon="mdi-account-circle"
        :to="ADMIN_ACCOUNT.path"
        title="Tài khoản của tôi"
        value="me"
      )

  v-app-bar
    v-app-bar-nav-icon(@click="drawer = !drawer")
    v-spacer
    v-btn(icon)
      v-icon(@click="handleLogout") mdi-logout

  v-main
    router-view
</template>

<style lang="sass" scoped>
.v-list-item--active
  background-color: #4483f7
</style>
