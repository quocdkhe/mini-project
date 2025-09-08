<script setup>
import { ref } from "vue";
import { APPOINTMENT_LIST } from "@/utils/urlPath";
const breadcrumbs = ref([
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Đặt lịch khám bệnh",
    disabled: true,
    to: "",
  },
]);
</script>

<template lang="pug">
v-container
  v-breadcrumbs(:items="breadcrumbs")
    template(v-slot:prepend)
      v-icon mdi-home
      
v-container.d-flex.justify-center.align-start.content-area.pt-md-8.pt-4.pb-12
  v-sheet.pa-md-12.pa-6.text-center(
    elevation="4"
    rounded="xl"
    max-width="500"
    width="100%"
  )
    v-icon(
      color="success"
      size="100"
      class="mb-8"
    ) mdi-check-circle

    h1.text-h4.font-weight-bold.mb-4(style="color: #1e293b;")
      | Đặt lịch thành công!

    p.text-body-1.mb-8(style="color: #475569; line-height: 1.7;")
      | Cảm ơn bạn đã sử dụng dịch vụ của Doctors Care.
      br
      | Xem lịch đã đặt tại đây.

    v-btn(
      color="blue"
      size="large"
      elevation="2"
      rounded="lg"
      :to="APPOINTMENT_LIST.path"
      min-width="200"
    ) Xem Lịch Đã Đặt

</template>

<style scoped lang="scss">
.fill-height {
  min-height: 100vh;
}
</style>
