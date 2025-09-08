// router/doctor.ts
import DoctorLayout from "../layouts/DoctorLayout.vue";
import Schedules from "../pages/doctor/Schedules.vue";
import SlotList from "../pages/doctor/SlotList.vue";
import DoctorAccount from "../pages/doctor/DoctorAccount.vue";

export default {
  path: "/doctor",
  name: "Doctor page",
  component: DoctorLayout,
  children: [
    { path: "quan-li-lich-kham", component: Schedules },
    { path: "len-lich-kham", component: SlotList },
    { path: "tai-khoan-cua-toi", component: DoctorAccount },
  ],
};
