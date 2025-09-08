<script setup lang="ts">
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import type { Specification, Doctor } from "@/types";
import { reactive, ref, onMounted, watch } from "vue";
import { handleException } from "@/utils/exception";
import api from "@/utils/api";
import { ALL_SPEC } from "@/utils/urlPath";
import DoctorDetailCard from "@/components/DoctorDetailCard.vue";
const toast = useToast();
const router = useRouter();

const specificationId = router.currentRoute.value.params.id;

const spec = reactive({
  name: "",
  description: "",
});

const doctors = ref<Doctor[]>([]);
const isLoading = ref<boolean>();
const cities = [
  { title: "Toàn quốc", value: "" },
  { title: "Hà Nội", value: "Hà Nội" },
  { title: "Hồ Chí Minh", value: "Hồ Chí Minh" },
];
const city = ref<string>();
const breadcrumbs = ref([
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Khám chuyên khoa",
    disabled: false,
    to: `${ALL_SPEC.path}`,
  },
]);

watch(city, async () => {
  try {
    isLoading.value = true;
    const response = await api.get(
      `/doctors/?specification_id=${specificationId}&city=${city.value}`
    );
    doctors.value = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});

onMounted(async () => {
  try {
    isLoading.value = true;
    const [specResponse, doctorResponse] = await Promise.all([
      api.get(`/specifications/${specificationId}`),
      api.get(`/doctors/?specification_id=${specificationId}`),
    ]);
    const { name, description, image } = specResponse.data;
    doctors.value = doctorResponse.data;
    breadcrumbs.value = [
      ...breadcrumbs.value,
      {
        title: name,
        disabled: true,
        to: "/",
      },
    ];
    Object.assign(spec, { name, description });
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});
</script>

<template lang="pug">

v-container
  v-breadcrumbs.mb-3(:items="breadcrumbs")
    template(v-slot:prepend)
      v-icon mdi-home
  
  h2.mb-3 {{spec.name}}

  p.font-weight-bold Bác sĩ chuyên khoa {{spec.name}}
  p.mb-3 {{spec.description}}


  // Address search box here
  v-row(align="start", justify="start")
    v-col(cols="3")
      v-select(
        v-model="city"
        :items="cities",
        item-title="title",
        item-value="value",
        label="Chọn tỉnh thành",
        density="comfortable"
        dense
      )

  // Doctor card here
  template(v-for="doctor in doctors" :key="doctor.doctor_id")
    DoctorDetailCard(:doctor="doctor")

</template>

<style scoped lang="scss"></style>
