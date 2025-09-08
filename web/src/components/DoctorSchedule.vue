<script setup lang="ts">
import { ref, watch } from "vue";
import { useToast } from "vue-toastification";
import { useRouter } from "vue-router";
import { handleException } from "@/utils/exception";
import api from "@/utils/api";
import { SLOT_BOOKING } from "@/utils/urlPath";
import { SLOTS } from "@/utils/urlPath";

const toast = useToast();
const router = useRouter();

const selectedDate = ref<string | null>(null);
const selectedSlotId = ref<number>();
const selectedSlot = ref<Slot>();
const isLoading = ref<boolean>(false);
const timeSlots = ref<Slot[]>([]);
const price = ref<number>(0);
const minDate = new Date().toISOString().split("T")[0];

const props = defineProps<{
  doctorId: number;
}>();

interface Slot {
  id: number;
  time_start: string;
  time_end: string;
  price: number;
  appointment: any;
}

watch(selectedDate, async () => {
  try {
    const response = await api.get(
      `${SLOTS.path}?doctor_id=${props.doctorId}&date=${selectedDate.value}`
    );
    timeSlots.value = response.data;
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }
});

const handleSelectSlot = (slot: Slot) => {
  selectedSlotId.value = slot.id;
  price.value = slot.price;
  selectedSlot.value = slot;
};

const handleBooking = () => {
  if (selectedSlot.value?.appointment?.id) {
    toast.info("Slot này đã có người đặt, vui lòng chọn lại");
    return;
  }
  router.push(`${SLOT_BOOKING.path}/${selectedSlotId.value}`);
};
</script>

<template lang="pug">
.d-flex.align-center.justify-space-between.date-picker
  v-text-field(
    v-model="selectedDate"
    :min="minDate" 
    type="date"
    label="Chọn ngày"
    prepend-inner-icon="mdi-calendar"
    density="comfortable"
  )

p.mb-2(v-if="selectedDate === null") Vui lòng chọn ngày

template(v-if="timeSlots && timeSlots.length")
  .mb-4
    .d-flex.align-center.mb-2
      v-icon.mr-1 mdi-calendar
      span.font-weight-medium LỊCH KHÁM

    .d-flex.flex-wrap.slot-list
      v-btn(
        v-for="(slot, index) in timeSlots",
        :key="index",
        :variant="'tonal'",
        :class="{ 'highlighted-slot': selectedSlotId === slot.id }"
        @click="handleSelectSlot(slot)"
      ) {{ slot.time_start.slice(0,5) + "-" + slot.time_end.slice(0,5) }}

  v-row.align-center.justify-space-between.mb-2
    v-col(cols="6")
      p.mb-1 Chọn slot để xem giá và đặt
      strong GIÁ KHÁM: 
      | {{ price?.toLocaleString() }}đ

    v-col(cols="auto")
      v-btn(color="blue", variant="elevated" @click="handleBooking") ĐẶT KHÁM

p.mb-2(v-if="selectedDate !== null && timeSlots.length === 0") Vui lòng chọn ngày khác
</template>

<style lang="scss" scoped>
.slot-list {
  gap: 8px;
}

.highlighted-slot {
  border: 1px solid #00bfff !important;
}

.date-picker {
  width: 200px;
}
</style>
