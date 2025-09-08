<script setup lang="ts">
import { ref, reactive, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import { handleException } from "@/utils/exception";
import stethoscope from "@/assets/stethoscope.webp";
import api from "@/utils/api";
import { CLINIC_LIST } from "@/utils/urlPath";

const router = useRouter();
const toast = useToast();

const clinicId = router.currentRoute.value.params.id;

const imageFile = ref<File | null>(null);
const imagePreview = ref<string>("");
const fileInput = ref<HTMLInputElement | null>(null);
const defaultImage = "";

const isLoading = ref(false);

const triggerFileInput = () => {
  fileInput.value?.click();
};

const onFileChange = (e: Event) => {
  const file = (e.target as HTMLInputElement).files?.[0];
  if (file) {
    imageFile.value = file;
    imagePreview.value = URL.createObjectURL(file);
  }
};

interface Clinic {
  name: string;
  address: string;
  city: string;
  description: string;
}

const form = reactive<Clinic>({
  name: "",
  address: "",
  city: "",
  description: "",
});

onMounted(async () => {
  try {
    const response = await api.get(`/clinics/${clinicId}`);
    const { name, address, city, description, image } = response.data;
    Object.assign(form, { name, address, city, description });
    imagePreview.value = image ? image : stethoscope;
  } catch (error: any) {
    handleException(toast, error, router);
  }
});

const handleSubmit = async () => {
  const payload = new FormData();
  Object.entries(form).forEach(([key, value]) => {
    payload.append(key, value);
  });

  if (imageFile.value) {
    payload.append("image", imageFile.value);
  }

  try {
    isLoading.value = true;
    await api.put(`/clinics/${clinicId}`, payload, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    toast.success("Cập nhật thành công");
    router.push(CLINIC_LIST.path);
  } catch (error: any) {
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
  v-row
    v-col(cols="12", sm="9")
      v-text-field(
        label="Tên",
        v-model="form.name",
        outlined,
        required
      )
      v-text-field(
        label="Địa chỉ",
        v-model="form.address",
        outlined,
        required
      )
      v-select(
        label="Thành phố",
        v-model="form.city",
        :items="['Hà Nội', 'Hồ Chí Minh']",
        outlined,
        required
      )
      v-textarea(
        label="Mô tả",
        v-model="form.description",
        outlined,
        auto-grow,
        required
      )
    v-col.d-flex.justify-center.flex-column(cols="12", sm="3")
      v-img(
        :height="240",
        :src="imagePreview || defaultImage"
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
    v-col.text-right(cols="12")
      v-btn(
        color="primary",
        @click="handleSubmit"
      ) LƯU THAY ĐỔI
</template>
