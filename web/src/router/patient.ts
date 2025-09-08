// router/patient.ts
import AllSpec from "@/pages/client/AllSpec.vue";
import PatientLayout from "../layouts/PatientLayout.vue";
import Homepage from "@/pages/client/Homepage.vue";
import AllClinic from "@/pages/client/AllClinic.vue";
import SpecAndDoctors from "@/pages/client/SpecAndDoctors.vue";
import DoctorDetail from "@/pages/client/DoctorDetail.vue";
import SlotBooking from "@/pages/client/SlotBooking.vue";
import Thankyou from "@/pages/client/Thankyou.vue";
import Appointments from "@/pages/client/Appointments.vue";
import PatientAccount from "@/pages/client/PatientAccount.vue";
import TopDoctor from "@/pages/client/TopDoctor.vue";
import ClinicAndDoctors from "@/pages/client/ClinicAndDoctors.vue";

export default {
  path: "/",
  name: "Doctors care",
  component: PatientLayout,
  children: [
    { path: "", component: Homepage, name: "Trang chu" },
    { path: "/chuyen-khoa", component: AllSpec, name: "Cac chuyen khoa" },
    {
      path: "/phong-kham",
      component: AllClinic,
      name: "Cac co so kham chua benh",
    },
    {
      path: "/phong-kham/:id",
      component: ClinicAndDoctors,
      name: "Chi tiet cs kham benh",
    },
    {
      path: "/chuyen-khoa/:id",
      component: SpecAndDoctors,
      name: "Chuyen khoa",
    },
    {
      path: "/bac-si/:id",
      component: DoctorDetail,
      name: "Bac si",
    },
    {
      path: "/dat-lich-kham-benh/:id",
      component: SlotBooking,
      name: "Dat lich kham benh",
    },
    {
      path: "/cam-on/",
      component: Thankyou,
      name: "Cam on",
    },
    {
      path: "/lich-kham",
      component: Appointments,
      name: "Lich kham",
    },
    {
      path: "/tai-khoan-cua-toi",
      component: PatientAccount,
      name: "Tai khoan cua toi",
    },
    {
      path: "/top-bs",
      component: TopDoctor,
      name: "Bac si noi bat",
    },
  ],
};
