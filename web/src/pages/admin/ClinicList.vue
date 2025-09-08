<script setup lang="ts">
import { onMounted, reactive } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import { handleException } from "@/utils/exception";
import hospital from "@/assets/default-hospital.png";
import type { State } from "@/types/index";
import api from "@/utils/api";
import { EDIT_CLINIC } from "@/utils/urlPath";

const router = useRouter();
const toast = useToast();

interface Clinic {
  id: number;
  name: string;
  image: string;
}

const state = reactive<State<Clinic>>({
  data: [],
  isLoading: false,
});

onMounted(async function () {
  try {
    state.isLoading = true;
    const response = await api.get("/clinics");
    state.data = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    state.isLoading = false;
  }
});
</script>

<template lang="pug">
v-progress-linear(
  v-if="state.isLoading",
  color="blue",
  indeterminate
)
v-container(v-else)
  h2.text-h6.font-weight-bold.mb-4 Cơ sở khám chữa bệnh
  v-table
    thead
      tr
        th ID
        th Ảnh
        th Tên cơ sở khám chữa bệnh
        th
    tbody
      tr(
        v-for="(clinic, index) in state.data",
        :key="clinic.id"
      )
        td {{ index + 1 }}
        td
          v-img(
            :src="clinic.image || hospital",
            height="48"
          )
        td {{ clinic.name }}
        td
          v-btn(
            :to="`${EDIT_CLINIC.path}/${clinic.id}`",
            size="small",
            color="primary"
          ) XEM CHI TIẾT
  v-btn.mt-6(
    color="primary",
    to="danh-sach-bv/them-moi"
  ) THÊM MỚI
</template>
