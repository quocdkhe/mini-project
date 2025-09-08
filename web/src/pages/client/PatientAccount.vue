<script setup lang="ts">
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import { reactive, ref, onMounted } from "vue";
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";

const toast = useToast();
const router = useRouter();

const breadcrumbs = ref([
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Tài khoản của tôi",
    disabled: true,
    to: "",
  },
]);

const formData = reactive({
  fullName: "",
  gender: "",
  phone: "",
  email: "",
  dob: "",
});

onMounted(async () => {
  try {
    const response = await api.get("/patients/me/");
    const data = response.data;
    formData.fullName = data.user.name;
    formData.gender = data.gender;
    formData.phone = data.user.phone;
    formData.email = data.user.email;
    formData.dob = data.date_of_birth;
  } catch (error: any) {
    handleException(toast, error, router);
  }
});

function buildPayload() {
  return {
    user: {
      name: formData.fullName,
      phone: formData.phone,
      email: formData.email,
    },
    date_of_birth: formData.dob,
    gender: formData.gender,
  };
}

async function submitForm() {
  try {
    let payload = buildPayload();
    await api.put("/patients/me", payload);
    toast.success("Cập nhật thành công");
  } catch (error: any) {
    handleException(toast, error, router);
  }
}
</script>

<template lang="pug">
v-container
  v-breadcrumbs(:items="breadcrumbs")
    template(v-slot:prepend)
      v-icon mdi-home

  v-card.elevation-2.pa-4
    v-card-title.text-h6.font-weight-bold Thông tin cá nhân
    v-card-text
      v-form(ref="form")
        // Họ và tên bệnh nhân
        v-text-field(
          label="Họ và tên bệnh nhân"
          v-model="formData.fullName"
          required
        )

        // Giới tính
        v-radio-group(
          v-model="formData.gender"
          row
          label="Giới tính"
        )
          v-radio(label="Nam" value="male")
          v-radio(label="Nữ" value="female")
          v-radio(label="Khác" value="other")

        // Số điện thoại liên hệ
        v-text-field(
          label="Số điện thoại liên hệ"
          v-model="formData.phone"
          required
        )

        // Địa chỉ Email
        v-text-field(
          label="Địa chỉ Email"
          v-model="formData.email"
        )

        // Ngày tháng năm sinh
        v-text-field(
          v-model="formData.dob"
          type="date"
          label="Chọn ngày"
          prepend-inner-icon="mdi-calendar"
          density="comfortable"
        )

        // Submit Button
        v-btn.mt-4(
          color="primary"
          @click="submitForm"
        ) Cập nhật thông tin cá nhân
</template>
