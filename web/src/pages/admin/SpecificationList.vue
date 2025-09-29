<script setup lang="ts">
import { reactive, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import { handleException } from "@/utils/exception";
import type { Specification, State } from "@/types/index";
import api from "@/utils/api";
import { EDIT_SPEC } from "@/utils/urlPath";

const router = useRouter();
const toast = useToast();

const state = reactive<State<Specification>>({
  data: [],
  isLoading: false,
});

onMounted(async () => {
  try {
    state.isLoading = true;
    const response = await api.get("/specifications/");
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
  h2.text-h6.font-weight-bold.mb-4 Các chuyên khoa
  v-table
    thead
      tr
        th STT
        th Ảnh
        th Tên chuyên khoa
        th
    tbody
      tr( v-for="(spec, index) in state.data", :key="spec.id" )
        td {{ index + 1 }}
        td
          v-img(
            :src="spec.image",
            width="100",
            contain
          )
        td {{ spec.name }}
        td
          v-btn(
            size="small",
            color="primary",
            :to="`${EDIT_SPEC.path}/${spec.id}`"
          ) XEM CHI TIẾT
  v-btn.mt-6(
    color="primary",
    to="/admin/cac-chuyen-khoa/them-moi"
  ) THÊM MỚI
</template>
