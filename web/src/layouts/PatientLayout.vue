<script lang="ts" setup>
import { logout } from "@/utils/auth";
import { useRouter } from "vue-router";
import { ref } from "vue";
import { type UserSession } from "@/types/index";
import { useToast } from "vue-toastification";
import { ALL_SPEC, ALL_CLINIC, APPOINTMENT_LIST } from "@/utils/urlPath";

const userString = localStorage.getItem("user");
const user: UserSession | null = userString ? JSON.parse(userString) : null;
const router = useRouter();
const toast = useToast();
const name = ref(user?.name);

const handleLogout = () => {
  logout(toast, router);
};

const loginClick = () => {
  router.push("/login");
};
</script>

<template lang="pug">

v-app
  v-app-bar(app flat)
    template(v-slot:prepend)
      v-icon mdi-pharmacy

    v-app-bar-title.font-weight-bold Doctors Care

    v-list.d-flex.align-center(style="flex-grow: 1")
      v-list-item.mx-2(title="Chuyên khoa" subtitle="Tìm bác sĩ theo chuyên khoa" :to="ALL_SPEC.path")
      v-list-item.mx-2(title="Cơ sở y tế" subtitle="Chọn bệnh viện và phòng khám" :to="ALL_CLINIC.path")
      v-list-item.mx-2(title="Bác sĩ" subtitle="Chọn bác sĩ giỏi" to="/top-bs" )

    v-btn(stacked, v-if="user" :to="APPOINTMENT_LIST.path")
      v-icon mdi-calendar
      span Lịch khám
    v-btn(stacked, v-if="user", to="/tai-khoan-cua-toi")
      v-icon mdi-account
      span {{ user.name }}
    v-btn(stacked, v-if="user", @click="handleLogout")
      v-icon mdi-logout
    v-btn(stacked, v-else, @click="loginClick")
      v-icon mdi-login
      span Đăng nhập


  v-main
    router-view
  
  v-footer.footer(padless)
    v-container
      v-row
        v-col(cols="12" md="6")
          h3.font-weight-bold.mb-4 Công ty cổ phần công nghệ Doctors Care
          v-row.mb-2(no-gutters)
            v-col(cols="auto")
              v-icon.mr-2 mdi-map-marker
            v-col Lorem ipsum dolor sit amet, consectetur adipiscing elit
          v-row.mb-2(no-gutters)
            v-col(cols="auto")
              v-icon.mr-2 mdi-email
            v-col abc@example.com
          v-row.mb-4(no-gutters)
            v-col(cols="auto")
              v-icon.mr-2 mdi-phone
            v-col 0987654321
          v-img(
            src="https://upload.wikimedia.org/wikipedia/commons/thumb/4/4f/Bocongthuong.png/120px-Bocongthuong.png"
            alt="Đã đăng ký Bộ Công Thương"
            contain
            max-width="120"
          )
        v-col.d-flex.align-center.justify-center(cols="12" md="6")
          v-img.mr-4(
            src="https://upload.wikimedia.org/wikipedia/commons/7/78/Google_Play_Store_badge_EN.svg"
            alt="Google Play"
            max-width="150"
          )
          v-img(
            src="https://developer.apple.com/assets/elements/badges/download-on-the-app-store.svg"
            alt="App Store"
            max-width="150"
          )
      v-row.mt-4.py-3.h-100(justify="left")
        v-col.white--text(cols="12") © 2025 Doctors Care
</template>

<style scoped lang="scss">
.v-app-bar {
  background-color: #dcfdfc;
}

.v-app-bar-title {
  font-weight: bold;
}

.v-list {
  background-color: #dcfdfc;
}

.footer {
  background-color: gainsboro;
}
</style>
