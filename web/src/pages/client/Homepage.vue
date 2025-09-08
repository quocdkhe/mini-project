<script setup lang="ts">
import SimpleCard from "@/components/SimpleCard.vue";
import DoctorCard from "@/components/DoctorCard.vue";
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { ref, onMounted } from "vue";
import api from "@/utils/api";
import { type Specification, type Clinic } from "@/types/index";
import { handleException } from "@/utils/exception";
import { ALL_CLINIC, ALL_SPEC } from "@/utils/urlPath";

const toast = useToast();
const router = useRouter();

const clinics = ref<Clinic[]>([]);
const specs = ref<Specification[]>([]);
const doctors = ref([]);
const isLoading = ref<boolean>();

onMounted(async () => {
  try {
    isLoading.value = true;
    const [clinicResponse, specResponse, doctorResponse] = await Promise.all([
      api.get("/clinics"),
      api.get("/specifications"),
      api.get("/doctors/top/"),
    ]);

    clinics.value = clinicResponse.data;
    specs.value = specResponse.data;
    doctors.value = doctorResponse.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});
</script>

<template lang="pug">

div.hero-section
  h1 NỀN TẢNG Y TẾ
  h2 CHĂM SÓC SỨC KHỎE TOÀN DIỆN
  div
    v-btn.ma-2(size="large", variant="plain")
      v-img(src="https://upload.wikimedia.org/wikipedia/commons/thumb/7/78/Google_Play_Store_badge_EN.svg/512px-Google_Play_Store_badge_EN.svg.png", width="150", contain)
    v-btn.ma-2(size="large", variant="plain")
      v-img(src="https://developer.apple.com/assets/elements/badges/download-on-the-app-store.svg", width="135", contain)

div.feature-section
  div.d-flex.justify-space-around.flex-wrap
    div.text-center.mx-8.my-4
      v-icon(size="36") mdi-hospital-building
      div.mt-2 Bệnh viện danh tiếng
    div.text-center.mx-8.my-4
      v-icon(size="36") mdi-thumb-up
      div.mt-2 Phòng khám chuyên nghiệp

    div.text-center.mx-8.my-4
      v-icon(size="36") mdi-account-group
      div.mt-2 Đội ngũ y bác sĩ giàu kinh nghiệm
    div.text-center.mx-8.my-4
      v-icon(size="36") mdi-clock-outline
      div.mt-2 Thời gian hợp lý



v-container
  v-row.mt-3
    v-col(cols="6")
      h2.pl-2 Các chuyên khoa
    v-col.d-flex.justify-end(cols="6")
      v-btn(color="blue", :to="ALL_SPEC.path") Xem thêm
  v-slide-group.pa-4(show-arrows)
    v-slide-group-item.ml-4(v-for="spec in specs", :key="spec.id")
      SimpleCard(:image="spec.image" :text="spec.name" :width="'250px'" :link="ALL_SPEC.path + '/' + spec.id")
        
  v-row.mt-3
    v-col(cols="6")
      h2.pl-2 Cơ sở y tế
    v-col.d-flex.justify-end(cols="6")
      v-btn(color="blue", :to="ALL_CLINIC.path") Xem thêm
  v-slide-group.pa-4(show-arrows)
    v-slide-group-item.ml-4(v-for="clinic in clinics", :key="clinic.id")
      SimpleCard(:image="clinic.image", :text="clinic.name", width="300px" :link="ALL_CLINIC.path + '/' + clinic.id")
        
        
div.doctors-section.mb-5
  v-container
    v-row.mt-3
      v-col
        h2.pl-2 Bác sĩ nổi bật
    v-slide-group.pa-4(show-arrows)
      v-slide-group-item.ml-4(v-for="doctor in doctors", :key="doctor.id")
        DoctorCard(:image="doctor.avatar", :name="doctor.name", :bookings="doctor.total_bookings").
</template>

<style lang="scss" scoped>
.feature-section {
  background-color: #f5f5f5;
}

.hero-section {
  background-image: url("https://quocdk-mini.s3.amazonaws.com/images/27973d04-169f-437c-9c1c-85d194ecadf6.png");
  background-size: cover;
  background-position: center;
  padding: 80px 16px;
  color: white;
  text-align: center;
}

.doctors-section {
  background-image: url("https://quocdk-mini.s3.amazonaws.com/images/63748ca5-659e-47ed-b925-0bd1a0549efb.png");
  background-size: cover;
  background-position: center;
}
</style>
