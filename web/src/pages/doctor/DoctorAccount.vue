<script setup lang="ts">
import { onMounted, reactive, ref } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import { handleException } from "@/utils/exception";
import type { Specification, Clinic } from "@/types/index";
import api from "@/utils/api";

const router = useRouter();
const toast = useToast();

interface Form {
  name: string;
  phone: string;
  email: string;
  specification_id: number;
  clinic_id: number;
  short_desc: string;
  long_desc: string;
}

const form = reactive<Form>({
  name: "",
  phone: "",
  email: "",
  specification_id: 0,
  clinic_id: 0,
  short_desc: "",
  long_desc: "",
});

const specifications = ref<Specification[]>([]);
const clinics = ref<Clinic[]>([]);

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

onMounted(async () => {
  try {
    const [clinicResponse, specResponse, doctorResponse] = await Promise.all([
      api.get("/clinics"),
      api.get("/specifications/"),
      api.get("/doctors/me"),
    ]);
    clinics.value = clinicResponse.data;
    specifications.value = specResponse.data;

    const doctorData = doctorResponse.data;
    Object.assign(form, {
      name: doctorData.user.name,
      email: doctorData.user.email,
      phone: doctorData.user.phone,
      clinic_id: doctorData.clinic_id,
      specification_id: doctorData.specification_id,
      long_desc: doctorData.long_desc,
      short_desc: doctorData.short_desc,
    });

    console.log(form.long_desc);

    avatarPreview.value = doctorData.user.avatar || defaultAvatar;
  } catch (error: any) {
    handleException(toast, error, router);
  }
});

async function submitForm() {
  try {
    const formData = new FormData();
    formData.append("name", form.name);
    formData.append("phone", form.phone);
    formData.append("email", form.email);
    formData.append("specification_id", form.specification_id.toString());
    formData.append("clinic_id", form.clinic_id.toString());
    formData.append("short_desc", form.short_desc);
    formData.append("long_desc", form.long_desc);

    // Object.entries(form).forEach(([key, value]) => {
    //   formData.append(key, value.toString());
    // });

    if (avatarFile.value) {
      formData.append("avatar", avatarFile.value);
    }
    await api.put("/doctors/me", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    toast.success("Thay đổi thành công");
  } catch (error: any) {
    handleException(toast, error, router);
  }
  // upload to backend
}
</script>

<template lang="pug">
v-container
v-form(@submit.prevent="submitForm" ref="formRef")
  v-row
    v-col(cols="12" md="8")
      v-row
        v-col(cols="12" md="6")
          v-text-field(label="Họ và tên" v-model="form.name")
        v-col(cols="12" md="6")
          v-text-field(label="Điện thoại" v-model="form.phone")
        v-col(cols="12")
          v-text-field(label="Email" v-model="form.email")
        v-col(cols="12" md="6")
          v-select(
            :items="specifications"
            item-title="name"
            item-value="id"
            label="Chuyên khoa"
            v-model="form.specification_id"
          )
        v-col(cols="12" md="6")
          v-select(
            :items="clinics"
            item-title="name"
            item-value="id"
            label="Bệnh viện"
            v-model="form.clinic_id"
          )
        v-col(cols="12")
          v-textarea(
            rows="2"
            label="Mô tả ngắn"
            v-model="form.short_desc"
          )
        v-col(cols="12")
          v-textarea(
            rows="6"
            label="Mô tả dài"
            v-model="form.long_desc"
          )

    //- Avatar Upload
    v-col(cols="12" md="4" class="d-flex flex-column align-center")
      v-avatar(size="240" class="mx-auto mb-2")
        v-img(:src="avatarPreview || defaultAvatar" cover)
      div.text-center
        v-btn(
          variant="outlined"
          size="small"
          @click="triggerFileInput"
        ) Thay đổi
      input(
        type="file"
        ref="fileInput"
        @change="onFileChange"
        hidden
      )

    v-col(cols="12" class="text-end")
      v-btn(color="primary" type="submit") LƯU THAY ĐỔI
</template>

<style scoped>
input[type="file"] {
  display: none;
}
</style>
