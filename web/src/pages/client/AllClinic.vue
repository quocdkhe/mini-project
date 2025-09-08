<script setup lang="ts">
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { ref, onMounted, watch } from "vue";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import { ALL_CLINIC } from "@/utils/urlPath";
import type { Clinic } from "@/types";
import SimpleCard from "@/components/SimpleCard.vue";
const toast = useToast();
const router = useRouter();

const isLoading = ref<boolean>(false);
const clinics = ref<Clinic[]>([]);
const city = ref<string>();

const items = [
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Tất cả cơ sở y tế",
    disabled: true,
  },
];

const cities = [
  { title: "Hà Nội", value: "Hà Nội" },
  { title: "Hồ Chí Minh", value: "Hồ Chí Minh" },
  { title: "Tất cả", value: "" },
];

watch(city, async () => {
  try {
    isLoading.value = true;
    const response = await api.get(`/clinics?city=${city.value}`);
    clinics.value = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});

onMounted(async () => {
  try {
    isLoading.value = true;
    const response = await api.get("/clinics");
    clinics.value = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});
</script>

<template lang="pug">
v-container
  v-breadcrumbs.mb-3(:items="items")
    template(v-slot:prepend)
      v-icon mdi-home
  v-row
    v-col(cols="3", class="ml-auto")
      v-select(
        v-model="city"
        :items="cities",
        item-title="title",
        item-value="value",
        label="Chọn tỉnh thành",
        density="comfortable"
        dense
      )
  hr

  v-row(no-gutters, class="justify-start")
    v-col(cols="auto", v-for="clinic in clinics", :key="clinic.id")
      SimpleCard(:image="clinic.image", :text="clinic.name", width="250px",  :link="ALL_CLINIC.path + '/' + clinic.id")

</template>
