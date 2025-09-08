<script setup lang="ts">
import { ref, onMounted } from "vue";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import type { Doctor } from "@/types";
import DoctorDetailCard from "@/components/DoctorDetailCard.vue";
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { ALL_CLINIC } from "@/utils/urlPath";

const toast = useToast();
const router = useRouter();
const clinicId = router.currentRoute.value.params.id;

const doctors = ref([]);
const clinic = ref();
const breadcrumbs = ref([
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Các cơ sở khám chữa bệnh",
    disabled: false,
    to: `${ALL_CLINIC.path}`,
  },
]);

onMounted(async () => {
  try {
    const [doctorResponse, clinicResponse] = await Promise.all([
      api.get(`/doctors/?clinic_id=${clinicId}`),
      api.get(`/clinics/${clinicId}`),
    ]);

    doctors.value = doctorResponse.data;
    clinic.value = clinicResponse.data;
    breadcrumbs.value = [
      ...breadcrumbs.value,
      {
        title: clinic.value.name,
        disabled: true,
        to: "/",
      },
    ];
  } catch (error: any) {
    handleException(toast, error, router);
  }
});
</script>
<template lang="pug">
v-container
  v-breadcrumbs.mb-3(:items="breadcrumbs")
    template(v-slot:prepend)
      v-icon mdi-home

  v-row(align="center", v-if="clinic")
    v-col(cols="12" md="2")
      v-img(
        :src="clinic.image",
        max-width="200",
        alt="Bệnh viện logo"
      )
    v-col(cols="12" md="10")
      h2.font-weight-bold {{ clinic.name }}
      h4.text--secondary {{ clinic.address }}
      p.mt-4 {{ clinic.description }}

  // Doctor card here
  template(v-for="doctor in doctors" :key="doctor.doctor_id")
    DoctorDetailCard(:doctor="doctor")
</template>
