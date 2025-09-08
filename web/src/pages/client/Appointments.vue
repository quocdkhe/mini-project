<script setup lang="ts">
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { handleException } from "@/utils/exception";
import { ref, onMounted } from "vue";
import ConfirmDialog from "@/components/ConfirmDialog.vue";
import api from "@/utils/api";
import doctor from "@/router/doctor";

const toast = useToast();
const router = useRouter();

interface Appointment {
  doctor_id: number;
  appointment_id: number;
  review_id: number;
  doctor_name: string;
  clinic_name: string;
  clinic_address: string;
  status: "pending" | "completed" | "cancelled";
  is_paid: boolean;
  reason_for_visiting: string;
  date: string;
  time_start: string;
  time_end: string;
}
const statusMap = {
  pending: "Đã xác nhận",
  completed: "Đã hoàn thành",
  cancelled: "Đã hủy",
};
const appointments = ref<Appointment[]>([]);
const selectedAppointmentId = ref<number>();
const selectedDoctorId = ref<number>();
const review = ref<string>();
const showConfirm = ref<boolean>(false);
const showReview = ref<boolean>(false);
const breadcrumbs = ref([
  {
    title: "Trang chủ",
    disabled: false,
    to: "/",
  },
  {
    title: "Lịch khám của tôi",
    disabled: true,
    to: "",
  },
]);

async function fetchAppointments() {
  try {
    const response = await api.get("/appointments/");
    appointments.value = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  }
}

onMounted(async () => {
  fetchAppointments();
});

const getMedicalRecordFile = async (appointmentId: any) => {
  try {
    const response = await api.get(`/appointments/${appointmentId}`);
    window.open(response.data, "_blank");
  } catch (error: any) {
    handleException(toast, error, router);
  }
};

function triggerShowConfirm(appointmentId: any) {
  selectedAppointmentId.value = appointmentId;
  showConfirm.value = true;
}

function triggerShowReview(appointmentId: any, doctorId: any) {
  selectedAppointmentId.value = appointmentId;
  selectedDoctorId.value = doctorId;
  showReview.value = true;
}

async function cancelAppointment() {
  try {
    const payload = new FormData();
    payload.append("status", "cancelled");
    await api.patch(`/appointments/${selectedAppointmentId.value}`, payload);
    toast.success("Hủy thành công");
    fetchAppointments();
  } catch (error: any) {
    handleException(toast, error, router);
  }
}

async function writeReview() {
  try {
    const payload = {
      appointment_id: selectedAppointmentId.value,
      doctor_id: selectedDoctorId.value,
      comment: review.value,
    };
    await api.post("/reviews", payload);
    toast.success("Thêm đánh giá thành công");
    showReview.value = false;
    fetchAppointments();
  } catch (error: any) {
    handleException(toast, error, router);
  }
}
</script>

<template lang="pug">
v-container
  v-breadcrumbs.mb-3(:items="breadcrumbs")
    template(v-slot:prepend)
      v-icon mdi-home

  div.mb-3(v-for="appointment in appointments")
    v-card.pa-4.ma-4.rounded-lg.elevation-2
      v-row(no-gutters)
        //- Doctor Icon
        v-col(cols="3", class="text-center")
          v-avatar.mx-auto.mb-2(size="100")
            v-img(src="https://cdn-icons-png.flaticon.com/512/387/387561.png", alt="doctor")
          div.mb-2
            v-icon.mr-1 mdi-clock-outline
            | {{ appointment.time_start.slice(0,5) }} - {{ appointment.time_end.slice(0,5) }}
          div.mb-4
            v-icon.mr-1 mdi-calendar
            | {{ appointment.date }}

        //- Appointment Details
        v-col(cols="9")
          div.mb-1 
            strong Bác sĩ:
            |  {{ appointment.doctor_name }}
          div.mb-1 
            strong Nơi khám:
            |  {{ appointment.clinic_address }}
          div.mb-1 
            strong Trạng thái:
            |  {{ statusMap[appointment.status] }}
          div.mb-1 
            strong Thanh toán:
            |  {{ appointment.is_paid ? 'Đã thanh toán' : 'Chưa thanh toán' }}
          div.mb-1 
            strong Lý do khám:
            |  {{ appointment.reason_for_visiting }}

        //- Time and Date + Button
      v-row(no-gutters, justify="end")
        v-btn.ml-2.mr-2(color="red", v-if="appointment.status === 'pending'", @click="triggerShowConfirm(appointment.appointment_id)") Hủy lịch hẹn
        v-btn.ml-2.mr-2(color="success", v-if="appointment.status === 'completed' && appointment.review_id === null", @click="triggerShowReview(appointment.appointment_id, appointment.doctor_id)") Viết đánh giá
        v-btn.ml-2.mr-2(color="blue", v-if="appointment.status === 'completed'", @click="getMedicalRecordFile(appointment.appointment_id)") Xem bệnh án

ConfirmDialog(
  v-model="showConfirm"
  title="Xác nhận"
  message="Bạn chắc chắn muốn hủy lịch khám này?"
  @confirm="cancelAppointment"
  @cancel="showConfirm = false"
)

v-dialog(v-model="showReview" max-width="600")
  v-card
    v-card-title.text-h6 Đánh giá của bạn

    v-card-text
      v-textarea(
        v-model="review"
        label="Nhập đánh giá..."
        rows="4"
        auto-grow
        outlined
      )

    v-card-actions.justify-end
      v-btn(text @click="showReview = false") Hủy
      v-btn(color="primary", @click="writeReview") Gửi



</template>
