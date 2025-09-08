<script setup lang="ts">
import DoctorShortInfo from "@/components/DoctorShortInfo.vue";
import DoctorSchedule from "@/components/DoctorSchedule.vue";
import ClinicAddress from "@/components/ClinicAddress.vue";
import { toRefs } from "vue";

interface DoctorCard {
  doctor_id: number;
  doctor_name: string;
  doctor_avatar: string;
  clinic_name: string;
  clinic_address: string;
  clinics_city: string;
  short_desc: string;
}

const props = defineProps<{
  doctor: DoctorCard;
}>();

const { doctor } = props;
</script>

<template lang="pug">
v-card.rounded-2xl.pa-4.mt-5(elevation="2")
  v-row(no-gutters)
    // Left Column
    v-col.d-flex(cols="12" md="6")
      DoctorShortInfo(
        :avatar="doctor.doctor_avatar"
        :name="doctor.doctor_name"
        :description="doctor.short_desc"
        :location="doctor.clinics_city"
        :canShowMore="true"
        :id="doctor.doctor_id"
      )

    v-divider.mx-4(vertical)

    // Right Column
    v-col(cols="12" md="5")
      DoctorSchedule(:doctorId="doctor.doctor_id")

      v-divider

      ClinicAddress(
        :name="doctor.clinic_name",
        link="",
        :address="doctor.clinic_address"
      )
</template>

<style lang="scss">
.v-card {
  border-radius: 1rem;
}
</style>
