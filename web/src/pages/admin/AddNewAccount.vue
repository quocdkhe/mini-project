<script setup lang="ts">
import type { Clinic, Specification } from "@/types/index";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import { ACCOUNT_MANAGEMENT } from "@/utils/urlPath";
import { ref, reactive, computed, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";

const router = useRouter();
const toast = useToast();

interface Form {
  name: string;
  email: string;
  phone: string;
  password: string;
  confirmPassword: string;
  role: string;
  specification_id: number;
  clinic_id: number;
}

const form = reactive<Form>({
  name: "",
  email: "",
  phone: "",
  password: "",
  confirmPassword: "",
  role: "",
  specification_id: 0,
  clinic_id: 0,
});

const roles = [
  { label: "Quản trị viên", value: "admin" },
  { label: "Bác sĩ", value: "doctor" },
];
const clinics = ref<Clinic[]>([]);
const specifications = ref<Specification[]>([]);
const isLoading = ref<boolean>(false);

// Computed to conditionally show extra fields
const showExtraFields = computed(() => form.role !== "admin");

const buildPayload = () => {
  return form.role === "admin"
    ? {
        name: form.name,
        phone: form.phone,
        email: form.email,
        role: form.role,
        password: form.password,
        avatar: "",
      }
    : {
        user: {
          name: form.name,
          phone: form.phone,
          email: form.email,
          role: form.role,
          password: form.password,
          avatar: "",
        },
        specification_id: form.specification_id,
        clinic_id: form.clinic_id,
        image: "",
        short_desc: "",
        long_desc: "",
      };
};

const passwordMatchRule = (value: string) =>
  value === form.password || "Mật khẩu không khớp";

const onRoleChange = () => {
  // Clear fields if switching to admin
  if (form.role === "admin") {
    form.specification_id = 0;
    form.clinic_id = 0;
  }
};

onMounted(async () => {
  try {
    isLoading.value = true;
    const [clinicResponse, specResponse] = await Promise.all([
      api.get("/clinics"),
      api.get("/specifications/"),
    ]);
    clinics.value = clinicResponse.data;
    specifications.value = specResponse.data;
  } catch (error) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});

const submitForm = async () => {
  let payload = buildPayload();
  try {
    isLoading.value = true;
    const url = form.role === "doctor" ? "/doctors/" : "/admins/";
    await api.post(url, payload);
    router.push(ACCOUNT_MANAGEMENT.path);
    toast.success("Thêm mới thành công");
  } catch (error) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
};
</script>

<template lang="pug">
v-progress-linear(
  v-if="isLoading",
  color="blue",
  indeterminate
)
v-container
  v-row(dense)
    v-col(cols="12", md="4")
      v-text-field(
        label="Họ và tên",
        v-model="form.name"
      )
    v-col(cols="12", md="4")
      v-text-field(
        label="Email",
        v-model="form.email"
      )
    v-col(cols="12", md="4")
      v-text-field(
        label="Điện thoại",
        v-model="form.phone"
      )
    v-col(cols="12", md="6")
      v-text-field(
        label="Mật khẩu",
        type="password",
        v-model="form.password"
      )
    v-col(cols="12", md="6")
      v-text-field(
        label="Nhập lại mật khẩu",
        type="password",
        :rules="[passwordMatchRule]"
        v-model="form.confirmPassword"
      )
    v-col(cols="12", md="6")
      v-select(
        label="Chọn vai trò",
        :items="roles",
        item-title="label",
        item-value="value",
        v-model="form.role",
        @change="onRoleChange"
      )
    v-col(cols="12", md="6", v-if="showExtraFields")
      v-select(
        label="Chọn chuyên khoa",
        :items="specifications",
        item-title="name",
        item-value="id",
        v-model="form.specification_id"
      )
    v-col(cols="12", v-if="showExtraFields")
      v-select(
        label="Cơ sở khám chữa bệnh đang làm việc",
        :items="clinics",
        item-title="name",
        item-value="id",
        v-model="form.clinic_id"
      )
    v-col.cols-12.text-right
      v-btn(
        color="primary",
        @click="submitForm"
      ) THÊM MỚI
</template>
