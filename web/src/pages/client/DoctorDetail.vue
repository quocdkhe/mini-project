<script setup lang="ts">
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { handleException } from "@/utils/exception";
import { ref, onMounted } from "vue";
import DoctorShortInfo from "@/components/DoctorShortInfo.vue";
import DoctorSchedule from "@/components/DoctorSchedule.vue";
import ClinicAddress from "@/components/ClinicAddress.vue";
import api from "@/utils/api";
const toast = useToast();
const router = useRouter();
const doctorId = router.currentRoute.value.params.id;

interface DoctorDetail {
  doctor_name: string;
  doctor_avatar: string;
  clinic_name: string;
  clinic_address: string;
  clinics_city: string;
  short_desc: string;
  long_desc: string;
}

interface DoctorReview {
  patient_name: string;
  comment: string;
  date: string; // ISO date string
}

const isLoading = ref<boolean>(false);
const doctor = ref<DoctorDetail>({
  doctor_name: "",
  doctor_avatar: "",
  clinic_name: "",
  clinic_address: "",
  clinics_city: "",
  short_desc: "",
  long_desc: "",
});
const reviews = ref<DoctorReview[]>([]);
const breadcrumbs = ref([
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Bác sĩ",
    disabled: true,
    to: "",
  },
]);

onMounted(async () => {
  try {
    isLoading.value = true;
    const [doctorResponse, reviewsResponse] = await Promise.all([
      api.get(`/doctors/{id}?doctor_id=${doctorId}`),
      api.get(`/reviews?doctor_id=${doctorId}`),
    ]);
    doctor.value = doctorResponse.data;
    console.log(doctorResponse.data);
    reviews.value = reviewsResponse.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});
</script>

<template lang="pug">

v-container(v-if="!isLoading")
  v-breadcrumbs.mb-3(:items="breadcrumbs")
    template(v-slot:prepend)
      v-icon mdi-home

  // Doctor short info first    
  v-row
    v-col.d-flex(cols="12" md="9")
      DoctorShortInfo(
        :avatar="doctor.doctor_avatar"
        :name="doctor.doctor_name"
        :description="doctor.short_desc"
        :location="doctor.clinics_city"
        :canShowMore="false"
      )

  v-row.mb-3
    // 2 cols for schedule and clinic
    v-col(cols="12" md="6")
      DoctorSchedule(:doctorId="doctorId")

    v-divider.mx-4(vertical)
    
    v-col(cols="12" md="5")
      ClinicAddress(
        :name="doctor?.clinic_name",
        link="#",
        :address="doctor?.clinic_address"
      )
  
  hr

  div.text-content.mt-5.mb-5 {{ doctor?.long_desc }}

  hr

  h3.mt-3.mb-3 Phản hồi của bệnh nhân sau khi thăm khám
  v-divider.mt-3

  template(v-if="reviews && reviews.length !== 0")
    .my-4(v-for="(review, index) in reviews" :key="index")
      div
        strong {{ review.patient_name }}
        span  - Đánh giá ngày {{ review.date }}

      .mt-2 {{ review.comment }}
      v-divider.mt-3
    
  p.mt-3(v-else) Hiện chưa có phản hồi nào


</template>

<style lang="scss" scoped>
.text-content {
  white-space: pre-line;
}
</style>
