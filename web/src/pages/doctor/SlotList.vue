<script setup lang="ts">
import AddSlotModal from "@/components/AddSlotModal.vue";
import QuickAddSlotModal from "@/components/QuickAddSlotModal.vue";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import { ref, watch, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import ConfirmDialog from "@/components/ConfirmDialog.vue";

const toast = useToast();
const router = useRouter();

interface Slot {
  id: number;
  time_start: string;
  time_end: string;
  price: number;
  appointment: any;
}

const selectedDate = ref();
const isLoading = ref<boolean>(false);
const slots = ref<Slot[]>([]);
const showConfirm = ref<boolean>(false);
const selectedSlotId = ref();

const triggerShowConfirm = (slotId: number) => {
  selectedSlotId.value = slotId;
  showConfirm.value = true;
};

async function fetchSlots() {
  try {
    isLoading.value = true;
    const response = await api.get(`/schedules/?date=${selectedDate.value}`);
    slots.value = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
}

watch(selectedDate, async () => {
  fetchSlots();
});

const removeSlot = async () => {
  try {
    await api.delete(`/slots/${selectedSlotId.value}`);
    fetchSlots();
    toast.success("Xóa thành công");
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
};

onMounted(async () => {
  selectedDate.value = new Date().toISOString().split("T")[0];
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
        th Slot
        th Giờ bắt đầu
        th Giờ kết thúc
        th Giá thành (VNĐ)
        th
    tbody
      tr(v-for="(slot, index) in slots" :key="slot.id")
        td {{ index + 1 }}
        td {{ slot.time_start.slice(0, 5) }}
        td {{ slot.time_end.slice(0, 5) }}
        td {{ slot.price.toLocaleString() }}
        td
          v-btn(
            color="error"
            size="small"
            @click="triggerShowConfirm(slot.id)"
          ) XÓA

  v-row.mt-6
    v-col(cols="auto")
      QuickAddSlotModal(
        :date="selectedDate"
        @slots-added="fetchSlots"
      )
    v-col(cols="auto")
      AddSlotModal(
        :date="selectedDate"
        @slot-added="fetchSlots"
      )

  ConfirmDialog(
    v-model="showConfirm"
    title="Xác nhận"
    message="Xác nhận xóa slot khám này ?"
    @confirm="removeSlot"
    @cancel="showConfirm = false"
  )
</template>
