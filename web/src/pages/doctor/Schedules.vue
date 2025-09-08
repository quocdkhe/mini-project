<script setup lang="ts">
import { onMounted, ref, watch } from "vue";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import ConfirmDialog from "@/components/ConfirmDialog.vue";

const toast = useToast();
const router = useRouter();

interface Appointment {
  id: number;
  patient_id: number;
  is_paid: boolean;
  status: "completed" | "pending" | "cancelled" | string; // extend as needed
  reason_for_visiting: string;
  medical_record_file: string | null;
}

interface Slot {
  id: number;
  time_start: string; // e.g., "08:30:00"
  time_end: string; // e.g., "09:00:00"
  price: number;
  appointment: Appointment | null;
}

interface Patient {
  id: number;
  date_of_birth: string;
  gender: string;
  user: {
    id: number;
    name: string;
    phone: string;
    email: string;
  };
}

const selectedDate = ref();
const schedules = ref<Slot[]>([]);
const isLoading = ref<boolean>(false);
const isUploading = ref<boolean>(false);
const selectedAppointmentId = ref<number>();
const selectedPatient = ref<Patient | null>();
const selectedPatientId = ref<number>();
const file = ref<File[]>([]);

const showConfirm = ref<boolean>(false);
const showUpload = ref<boolean>(false);
const showPatientDetail = ref<boolean>(false);

function getStatus(slot: Slot) {
  if (!slot.appointment || Object.keys(slot.appointment).length === 0) {
    return "Chưa đặt";
  } else {
    switch (slot.appointment?.status) {
      case "pending":
        return "Đã đặt lịch";
      case "cancelled":
        return "Đã bị hủy";
      case "completed":
        return "Đã hoàn thành";
    }
  }
  return "";
}

const triggerShowConfirm = (appointmentId: number) => {
  selectedAppointmentId.value = appointmentId;
  showConfirm.value = true;
};

const triggerShowUpload = (appointmentId: number) => {
  selectedAppointmentId.value = appointmentId;
  showUpload.value = true;
};

const triggerShowPatientDetail = (patientId: number, appointmentId: number) => {
  selectedAppointmentId.value = appointmentId;
  selectedPatientId.value = patientId;
  showPatientDetail.value = true;
};

const getReasonForVisiting = () => {
  const slot = schedules.value.find(
    (s) => s.appointment?.id === selectedAppointmentId.value
  );
  return slot?.appointment?.reason_for_visiting;
};

async function handleUploadFile() {
  if (!file.value || file.value.length === 0) {
    toast.error("Vui lòng chọn một tệp.");
    return;
  }

  const formData = new FormData();
  formData.append("mr_file", file.value[0]);
  formData.append("status", "completed");

  try {
    isUploading.value = true;
    await api.patch(`/appointments/${selectedAppointmentId.value}`, formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    toast.success("Tải lên thành công");
    file.value = [];
    showUpload.value = false;
    fetchSlots();
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isUploading.value = false;
  }
}

async function fetchSlots() {
  try {
    isLoading.value = true;
    const response = await api.get(`/schedules/?date=${selectedDate.value}`);
    schedules.value = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
}

async function cancelAppointment() {
  try {
    const payload = new FormData();
    payload.append("status", "cancelled");
    await api.patch(`/appointments/${selectedAppointmentId.value}`, payload);
    const response = await api.get(`/schedules/?date=${selectedDate.value}`);
    schedules.value = response.data;
    // if the update completed in the backend
    toast.success("Hủy thành công");
  } catch (error: any) {
    handleException(toast, error, router);
  }
}

watch(showPatientDetail, async (newVal) => {
  if (newVal) {
    try {
      const response = await api.get(`/patients/${selectedPatientId.value}`);
      selectedPatient.value = response.data;
    } catch (error: any) {
      handleException(toast, error, router);
    }
  }
});

const getMedicalRecordFile = async (appointmentId: any) => {
  try {
    const response = await api.get(`/appointments/${appointmentId}`);
    window.open(response.data, "_blank");
  } catch (error: any) {
    handleException(toast, error, router);
  }
};

onMounted(async () => {
  selectedDate.value = new Date().toISOString().split("T")[0];
});

watch(selectedDate, () => {
  fetchSlots();
});
</script>

<template lang="pug">
v-progress-linear(v-if="isLoading" color="blue" indeterminate)

v-container(fluid)
  h2.text-h6.font-weight-bold.mb-4 Lịch khám
  v-row
    v-col(cols="12" md="4")
      v-text-field(
        v-model="selectedDate"
        type="date"
        label="Chọn ngày"
        prepend-inner-icon="mdi-calendar"
        density="comfortable"
        variant="outlined"
      )

  v-table
    thead
      tr
        th STT
        th Slot
        th Tình trạng
        th Thanh toán
        th Giá (VNĐ)
        th Hành động
    tbody
      tr(v-for="(slot, index) in schedules" :key="slot.id")
        td {{ index + 1 }}
        td {{ slot.time_start.slice(0, 5) + " - " + slot.time_end.slice(0, 5) }}
        td {{ getStatus(slot) }}
        td {{ slot.appointment?.is_paid ? "Đã thanh toán" : "Chưa thanh toán" }}
        td {{ slot.price.toLocaleString() }}
        td
          v-btn(
            v-if="['pending'].includes(slot.appointment.status)"
            color="error"
            size="small"
            class="me-2"
            @click="triggerShowConfirm(slot.appointment?.id)"
          ) TỪ CHỐI

          v-btn(
            v-if="slot?.appointment?.status"
            color="primary"
            size="small"
            class="me-2"
            @click="triggerShowPatientDetail(slot.appointment.patient_id, slot.appointment.id)"
          ) CHI TIẾT


          v-btn(
            v-if="['completed'].includes(slot.appointment.status)"
            color="primary"
            size="small"
            class="me-2"
            @click="getMedicalRecordFile(slot.appointment?.id)"
          ) XEM BỆNH ÁN

          v-btn(
            v-if="['pending'].includes(slot.appointment.status)"
            size="small"
            class="me-2"
            color="success"
            @click="triggerShowUpload(slot.appointment.id)"
          ) TẢI BỆNH ÁN
  
  ConfirmDialog(
    v-model="showConfirm"
    title="Xác nhận"
    message="Bạn chắc chắn muốn hủy lịch khám này?"
    @confirm="cancelAppointment"
    @cancel="showConfirm = false"
  )

  v-dialog(v-model="showUpload" max-width="500" persistent)
    v-card
      v-card-title.text-h6 Tải lên bệnh án
      v-card-text
        v-file-input(
          v-model="file"
          label="Chọn file"
          accept=".pdf,.jpg,.png,.docx"
          prepend-icon="mdi-file-upload"
          show-size
          clearable
        )
      v-card-actions
        v-spacer
        v-btn(text @click="showUpload = false") Hủy
        v-progress-circular(
          v-if="isUploading"
          :width="3"
          color="primary"
          indeterminate
        )
        v-btn(
          v-else
          color="primary"
          text
          @click="handleUploadFile"
        ) Tải lên
  
  v-dialog(v-model="showPatientDetail" max-width="500")
    v-card(v-if="selectedPatient")
      v-card-text
        div.text-subtitle-1.font-weight-bold.mb-4 Thông tin bệnh nhân
        div
          strong Tên bệnh nhân:
          |  {{ selectedPatient?.user.name }}
        div
          strong Số điện thoại:
          |  {{ selectedPatient?.user.phone }}
        div
          strong Email:
          |  {{ selectedPatient?.user.email }}
        div
          strong Ngày sinh:
          |  {{ selectedPatient?.date_of_birth}}
        div
          strong Giới tính:
          |  {{ selectedPatient?.gender }}
        div
          strong Lí do thăm khám:
          |  {{ getReasonForVisiting() }}

      v-card-actions
        v-spacer
        v-btn(color="primary" @click="showPatientDetail = false") Đóng
</template>
