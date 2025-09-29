<script setup lang="ts">
import { ref, reactive } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import stethoscope from "@/assets/stethoscope.webp";
import { handleException } from "@/utils/exception";
import api from "@/utils/api";
import { SPEC_LIST } from "@/utils/urlPath";

const router = useRouter();
const toast = useToast();

interface Form {
  name: string;
  description: string;
}

const imageFile = ref<File | null>(null);
const imagePreview = ref<string | null>(null);
const defaultImage = stethoscope;
const fileInput = ref<HTMLInputElement | null>(null);

const isAdding = ref<boolean>(false);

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
    await api.post("/specifications/", payload, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    toast.success("Thêm mới thành công");
    router.push(SPEC_LIST.path);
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
    v-col.text-left(cols="12")
      v-btn(
        @click="handleSubmit",
        color="primary"
      ) Thêm
</template>
