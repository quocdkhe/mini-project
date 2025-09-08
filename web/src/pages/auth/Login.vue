<script lang="ts" setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "@/utils/api";
import { useToast } from "vue-toastification";
import { login } from "@/utils/auth";
import { handleException } from "@/utils/exception";
import type { DecodedToken } from "@/types/index";

const email = ref("");
const password = ref("");
const router = useRouter();
const toast = useToast();

const handleLogin = async () => {
  try {
    const response = await api.post("/login", {
      email: email.value,
      password: password.value,
    });

    const decoded: DecodedToken = login(response.data.token);
    const role = decoded.user.role;

    router.push(role === "patient" ? "/" : "/" + role);
    toast.success("Đăng nhập thành công");
  } catch (error: any) {
    handleException(toast, error, router);
  }
};
</script>

<template lang="pug">
v-app
  v-main
    v-container.fill-height(fluid)
      v-row(align="center", justify="center")
        v-col(cols="12", sm="8", md="4")
          v-card.pa-6(elevation="2")
            h1.text-h4.font-weight-bold.mb-6 Đăng nhập
            v-form
              v-text-field(
                v-model="email",
                label="Email",
                type="email",
                variant="outlined",
                color="primary",
                class="mb-4",
                required
              )
              v-text-field(
                v-model="password",
                label="Mật khẩu",
                type="password",
                variant="outlined",
                color="primary",
                class="mb-4",
                required
              )
              v-btn(
                block,
                color="primary",
                size="large",
                class="mb-4",
                @click="handleLogin"
              ) ĐĂNG NHẬP
              div.text-center
                span Chưa có tài khoản? 
                RouterLink.text-primary.text-decoration-underline(to="/register") Đăng kí
</template>
