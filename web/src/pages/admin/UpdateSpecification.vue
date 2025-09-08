<script setup lang="ts">
import { ref, reactive, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import { handleException } from "@/utils/exception";
import stethoscope from "@/assets/stethoscope.webp";
import api from "@/utils/api";
import { SPEC_LIST } from "@/utils/urlPath";

const router = useRouter();
const toast = useToast();

interface Form {
  name: string;
  description: string;
}

const specificationId = router.currentRoute.value.params.id;
const imageFile = ref<File | null>(null);
const imagePreview = ref<string>("");
const fileInput = ref<HTMLInputElement | null>(null);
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

const form = reactive<Form>({
  name: "",
  description: "",
});

onMounted(async () => {
  try {
    isLoading.value = true;
    const response = await api.get(`/specifications/${specificationId}`);
    const { name, description, image } = response.data;
    Object.assign(form, { name, description });
    imagePreview.value = image ? image : stethoscope;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});

const handleSubmit = async () => {
  const payload = new FormData();
  payload.append("name", form.name);
  payload.append("description", form.description);
  if (imageFile.value) {
    payload.append("image", imageFile.value);
  }
  try {
    isLoading.value = true;
    await api.put(`/specifications/${specificationId}`, payload, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    toast.success("Cập nhật thành công");
    router.push(SPEC_LIST.path);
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
  h2.text-h6.font-weight-bold.mb-4 Thêm chuyên khoa
  v-row
    v-col(cols="12", sm="9")
      v-row
        v-col(cols="12")
          v-text-field(
            label="Tên chuyên khoa",
            v-model="form.name",
            outlined,
            required
          )
        v-col(cols="12")
          v-textarea(
            label="Mô tả",
            v-model="form.description",
            outlined,
            required,
            auto-grow,
            rows="3"
          )
    v-col.d-flex.justify-center.flex-column(cols="12", sm="3")
      v-img(
        :src="imagePreview",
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
      ) Cập nhật
</template>
