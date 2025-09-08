<script setup lang="ts">
import { reactive } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import api from "@/utils/api";
import { LOGIN } from "@/utils/urlPath";

const router = useRouter();
const toast = useToast();
const form = reactive({
  name: "",
  email: "",
  password: "",
  retypePassword: "",
});

const handleRegister = async () => {
  const newPatient = {
    user: {
      name: form.name,
      phone: "",
      email: form.email,
      role: "patient",
      password: form.password,
      avatar: "",
    },
    date_of_birth: "1900-01-01",
    gender: "other",
  };
  if (form.password !== form.retypePassword) {
    toast.error("Vui lòng nhập lại mật khẩu");
    return;
  }

  try {
    await api.post("/register", newPatient);
    toast.success("Đăng kí thành công");
    router.push(LOGIN.path);
  } catch (error: any) {
    const statusCode = error.response.status;
    if (statusCode === 400) {
      toast.error("Email này đã tồn tại");
    } else {
      toast.error("Mã lỗi: " + statusCode);
    }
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
            h1.text-h4.font-weight-bold.mb-6 Đăng kí tài khoản
            v-form(@submit.prevent="handleRegister")
              v-text-field(
                v-model="form.name",
                label="Họ và tên",
                type="email",
                variant="outlined",
                color="primary",
                class="mb-4",
                required
              )
              v-text-field(
                v-model="form.email",
                label="Email",
                type="email",
                variant="outlined",
                color="primary",
                class="mb-4",
                required
              )
              v-text-field(
                v-model="form.password",
                label="Mật khẩu",
                type="password",
                variant="outlined",
                color="primary",
                class="mb-4",
                required
              )
              v-text-field(
                v-model="form.retypePassword",
                label="Nhập lại mật khẩu",
                type="password",
                variant="outlined",
                color="primary",
                class="mb-4",
                required
              )
              v-btn(
                type="submit",
                block,
                color="primary",
                size="large",
                class="mb-4"
              ) đăng kí
              div.text-center
                span Đã có tài khoản? 
                RouterLink.text-primary.text-decoration-underline(to="/login") Đăng nhập
</template>
