<script setup lang="ts">
import { reactive, ref } from "vue";
import hospital from "@/assets/default-hospital.png";
import api from "@/utils/api";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import { handleException } from "@/utils/exception";
import { CLINIC_LIST } from "@/utils/urlPath";

const router = useRouter();
const toast = useToast();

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
const isAdding = ref<boolean>(false);

const imageFile = ref<File | null>(null);
const imagePreview = ref<string | null>(null);
const defaultImage = hospital;
const fileInput = ref<HTMLInputElement | null>(null);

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

const handleSubmit = async () => {
  const payload = new FormData();
  Object.entries(form).forEach(([key, value]) => {
    payload.append(key, value);
  });
  if (imageFile.value) {
    payload.append("image", imageFile.value);
  }

  try {
    isAdding.value = true;
    await api.post("/clinics/", payload, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    toast.success("Thêm mới thành công");
    router.push(CLINIC_LIST.path);
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isAdding.value = false;
  }
};
</script>

<template lang="pug">
v-progress-linear(
  v-if="isAdding",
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
