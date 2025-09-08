<script setup lang="ts">
import { ref, onMounted } from "vue";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { DOCTOR_DETAIL } from "@/utils/urlPath";

const toast = useToast();
const router = useRouter();

const doctors = ref([]);
const breadcrumbs = ref([
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Bác sĩ nổi bật",
    disabled: true,
    to: "",
  },
]);
onMounted(async () => {
  try {
    const doctorResponse = await api.get("/doctors/top/");
    doctors.value = doctorResponse.data;
  } catch (error: any) {
    handleException(toast, error, router);
  }
});

function goToDoctor(doctorId: number) {
  router.push(`${DOCTOR_DETAIL.path}/${doctorId}`);
}
</script>

<template lang="pug">
v-container
  v-breadcrumbs(:items="breadcrumbs")
    template(v-slot:prepend)
      v-icon mdi-home

  v-card.pa-4(elevation="0", v-if="doctors")
    h3.font-weight-bold Bác sĩ nổi bật

    v-card(
      v-for="(doctor, index) in doctors",
      :key="index",
      class="mb-2",
      outlined,
      rounded,
      @click="goToDoctor(doctor.doctor_id)",
      hover
    )
      v-row.align-center.no-gutters(class="py-2 px-2")
        v-col(cols="auto")
          v-avatar(size="70")
            v-img(:src="doctor.avatar")

        v-col
          div.text-h6.font-weight-regular {{ doctor.name }}
          div.text-body-2.text-grey-darken-1 Đã đặt khám: {{ doctor.total_bookings }}
      v-divider

    
</template>

<style scoped>
h3 {
  margin-bottom: 12px;
}
</style>
