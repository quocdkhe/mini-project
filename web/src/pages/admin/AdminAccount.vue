<script lang="ts" setup>
import { ref, onMounted, reactive } from "vue";
import { useToast } from "vue-toastification";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import { useRouter } from "vue-router";

const toast = useToast();
const router = useRouter();

interface FormDataType {
  name: string;
  phone: string;
  email: string;
}

const form = reactive<FormDataType>({
  name: "",
  phone: "",
  email: "",
});

const isLoading = ref<boolean>(false);
const avatarFile = ref<File | null>(null);
const avatarPreview = ref<string | null>(null);
const defaultAvatar = "";
const fileInput = ref<HTMLInputElement | null>(null);

const triggerFileInput = () => {
  fileInput.value?.click();
};

const onFileChange = (e: Event) => {
  const file = (e.target as HTMLInputElement).files?.[0];
  if (file) {
    avatarFile.value = file;
    avatarPreview.value = URL.createObjectURL(file);
  }
};

const handleSubmit = async () => {
  const payload = new FormData();
  // Loop through the form object
  Object.entries(form).forEach(([key, value]) => {
    payload.append(key, value);
  });
  if (avatarFile.value) {
    payload.append("avatar", avatarFile.value);
  }

  try {
    isLoading.value = true;
    await api.put("/admins/me", payload, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    toast.success("Thay đổi thành công");
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
};

onMounted(async () => {
  try {
    const response = await api.get("admins/me");
    const { name, phone, email, avatar } = response.data;
    Object.assign(form, { name, phone, email });
    avatarPreview.value = avatar;
  } catch (error: any) {
    handleException(toast, error, router);
  }
});
</script>

<template lang="pug">
v-container
  h2.text-h6.font-weight-bold.mb-4 Tài khoản của tôi
  v-row
    v-col(cols="12", sm="9")
      v-row
        v-col(cols="12", sm="6")
          v-text-field(
            label="Họ và tên",
            v-model="form.name",
            outlined,
            required
          )
        v-col(cols="12", sm="6")
          v-text-field(
            label="Điện thoại",
            v-model="form.phone",
            outlined,
            required
          )
        v-col(cols="12")
          v-text-field(
            label="Email",
            v-model="form.email",
            outlined,
            required
          )
    v-col.d-flex.justify-center.flex-column(cols="12", sm="3")
      v-avatar.mx-auto.mb-2(size="240")
        v-img(
          :src="avatarPreview || defaultAvatar",
          cover
        )
      div.text-center
        v-btn(
          variant="outlined",
          size="small",
          @click="triggerFileInput"
        ) Thay đổi
      input(
        type="file",
        ref="fileInput",
        @change="onFileChange",
        hidden
      )
  v-row
    v-col.text-left(cols="12")
      v-btn(
        @click="handleSubmit",
        color="primary"
      ) LƯU THAY ĐỔI
</template>

<style scoped></style>
